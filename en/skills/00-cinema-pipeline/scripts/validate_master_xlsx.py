#!/usr/bin/env python3
"""Unified validator for the 8-Sheet Master AI Film Production XLSX ({ProjectName}_AI_Production_Master.xlsx)."""

import argparse
import importlib.util
import json
import re
import sys
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook

BUDGET_SCRIPT = Path(__file__).resolve().parent / "check_prompt_budget.py"
_spec = importlib.util.spec_from_file_location("check_prompt_budget", BUDGET_SCRIPT)
budget_mod = importlib.util.module_from_spec(_spec)
assert _spec and _spec.loader
_spec.loader.exec_module(budget_mod)

VALID_DIFFICULTIES = {"Low", "Medium", "High"}
ALLOWED_PLATFORMS = {"SD", "KL", "H3", "MG2", "VEO", "SR2", "RW4"}
CONTINUOUS_RE = re.compile(r"(continuous\s*0?s?|0s|seamless|immediate)", re.I)
PROP_TAG_RE = re.compile(r"@PROP_[A-Z0-9_]+")
LEAKAGE_RE = re.compile(
    r"\b(scene\s+\d+|previous\s+shot|last\s+shot|as\s+above|same\s+as\s+before|continues\s+from)\b",
    re.I,
)
BANNED_COMPOSERS = [
    "Hans Zimmer", "John Williams", "Howard Shore", "Danny Elfman",
    "Hildur Gudnadottir", "Hildur Guðnadóttir", "Ludwig Goransson", "Ludwig Göransson",
    "Daniel Pemberton", "Nicholas Britell", "Colin Stetson", "Jonny Greenwood",
    "Gustavo Santaolalla", "Ennio Morricone", "Joe Hisaishi", "Ryuichi Sakamoto",
    "Max Richter", "Trent Reznor", "Thomas Newman", "Alexandre Desplat",
]


def _split_tags(val: str) -> list[str]:
    return [t.strip() for t in re.split(r"[,\s]+", val) if t.strip().startswith("@")]


def _extract_hand_props_from_text(state_text: str) -> set[str]:
    """Extract carried @PROP_ tags unless explicitly marked empty/exit."""
    tags = set()
    for line in re.split(r"[|;]", state_text):
        low = line.lower()
        if any(
            kw in low
            for kw in (
                "none", "empty", "no prop", "prop_exit", "put down", "puts down",
                "set down", "sets down", "released", "drops", "dropped", "leaves",
                "empty hand", "empty-handed", "hands empty",
            )
        ):
            continue
        tags.update(PROP_TAG_RE.findall(line))
    return tags


def validate_master_xlsx(
    xlsx_path: Path,
    target_duration: float | None = None,
    allow_30s: bool = True,
    stage: str = "g4",
    min_duration: float = 4.0,
) -> dict:
    errors: list[str] = []
    warnings: list[str] = []

    wb = load_workbook(xlsx_path, data_only=True)
    if len(wb.sheetnames) != 8:
        errors.append(f"Expected 8 standard sheets, found {len(wb.sheetnames)}: {wb.sheetnames}")
        return {"passed": False, "errors": errors, "warnings": warnings}

    # Global Higgsfield leak scan across ALL 8 sheets
    for s_idx, ws in enumerate(wb.worksheets, start=1):
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            for c_idx, val in enumerate(row, start=1):
                if isinstance(val, str):
                    leaks = budget_mod.find_higgsfield_leaks(val)
                    if leaks:
                        errors.append(f"Sheet{s_idx} R{r_idx}C{c_idx} leaked banned platform identifier(s) {leaks}!")

    # Sheet 1 checks
    ws1 = wb.worksheets[0]
    if ws1.freeze_panes != "A2":
        errors.append(f"Sheet1 must freeze top row (freeze_panes='A2'), current={ws1.freeze_panes}")

    rows1 = list(ws1.iter_rows(values_only=True))
    if len(rows1) < 2:
        errors.append("Sheet1 has no data rows.")
        return {"passed": False, "errors": errors, "warnings": warnings}

    header1 = [str(c) for c in rows1[0] if c is not None]
    if len(header1) != 35:
        errors.append(f"Sheet1 header must contain 35 columns, found {len(header1)}.")

    durations: list[float] = []
    used_tags: set[str] = set()
    seg_ids_in_s1: set[str] = set()
    max_cap = 30.0 if allow_30s else 30.0
    prev_outgoing = ""
    prev_sid = ""

    for r_idx, row in enumerate(rows1[1:], start=2):
        cells = row[:35]
        if len(row) != 35 or any(v is None or str(v).strip() == "" for v in cells):
            errors.append(f"Sheet1 row {r_idx} does not have 35 columns or contains blank cells.")
            continue

        # Cols 1..32 must have zero raw newlines
        for c_idx in range(32):
            val = cells[c_idx]
            if isinstance(val, str) and ("\n" in val or "\r" in val):
                errors.append(f"Sheet1 row {r_idx} col {c_idx+1} contains forbidden newline \\n.")

        seg_id = str(cells[0]).strip()
        seg_ids_in_s1.add(seg_id)
        timecode = str(cells[1]).strip()
        dur_raw = cells[2]
        scene_tag = str(cells[5]).strip()
        elem_tags = str(cells[6]).strip()
        incoming_state = str(cells[13]).strip()
        outgoing_state = str(cells[14]).strip()
        emo_int = cells[15]
        diff = str(cells[25]).strip()
        platform = str(cells[26]).strip()
        downgrade = str(cells[27]).strip()
        elaboration = str(cells[28]).strip()
        self_check = str(cells[29]).strip()
        acting_guide = str(cells[32]).strip()
        video_prompt = str(cells[33]).strip()
        blender_previs = str(cells[34]).strip()

        if not re.match(r"^S\d{2,3}[a-z]?$", seg_id):
            errors.append(f"Row {r_idx} segment_id '{seg_id}' has invalid format (expected e.g. S01).")
        if not re.match(r"^(\d{2}:)?\d{2}:\d{2}-(\d{2}:)?\d{2}:\d{2}$", timecode):
            errors.append(f"[{seg_id}] Invalid timecode '{timecode}' (expected mm:ss-mm:ss).")

        dur: float | None = None
        try:
            dur = float(dur_raw)
            if dur < min_duration or dur > max_cap:
                errors.append(
                    f"[{seg_id}] Duration {dur}s is outside allowed range [{min_duration:g}, {max_cap:g}]."
                )
            durations.append(dur)
        except (TypeError, ValueError):
            errors.append(f"[{seg_id}] Duration '{dur_raw}' is not a valid number.")

        if dur is not None and dur >= 15.0:
            if blender_previs in {"", "None", "[None]", "[TBD]", "-"}:
                warnings.append(
                    f"[{seg_id}] Duration {dur}s qualifies as a long take / complex shot group (15-30s); "
                    "strongly recommend generating a 07 Blender EEVEE previs reference video and locking its controls in Col 35."
                )

        try:
            ei = int(float(emo_int))
            if not (1 <= ei <= 10):
                errors.append(f"[{seg_id}] Emotional intensity {ei} must be between 1 and 10.")
        except (TypeError, ValueError):
            errors.append(f"[{seg_id}] Emotional intensity '{emo_int}' is not an integer.")

        if diff not in VALID_DIFFICULTIES:
            errors.append(f"[{seg_id}] Invalid AI Difficulty '{diff}' (must be Low/Medium/High).")
        if diff == "High" and downgrade.lower() in {"[none]", "none", "-", "[tbd]", ""}:
            errors.append(f"[{seg_id}] High-difficulty segment must specify a downgrade plan.")

        if not any(p in platform.upper() for p in ALLOWED_PLATFORMS):
            errors.append(
                f"[{seg_id}] Target platform '{platform}' is missing a valid code (SD/KL/H3/MG2/VEO/SR2/RW4)."
            )

        if incoming_state in {"", "[None]", "None"} or outgoing_state in {"", "[None]", "None"}:
            errors.append(f"[{seg_id}] Incoming State and Outgoing State cannot be empty.")

        # Cross-segment continuous hand-prop check
        if prev_sid and CONTINUOUS_RE.search(incoming_state):
            prev_props = _extract_hand_props_from_text(prev_outgoing)
            curr_props = _extract_hand_props_from_text(incoming_state)
            dropped = prev_props - curr_props
            if dropped and not re.search(
                r"(prop_exit|put\s+down|puts\s+down|set\s+down|sets\s+down|released|release|drops|dropped|leaves|left\s+behind|hands?\s+off)",
                incoming_state,
                re.I,
            ):
                errors.append(
                    f"[{prev_sid} -> {seg_id}] CONTINUITY_BLOCK DROPPED_PROP: {prev_sid} handed off prop(s) "
                    f"{sorted(dropped)}, which vanished in continuous {seg_id} Incoming State without a prop-exit event!"
                )

        if "||" not in elaboration:
            warnings.append(f"[{seg_id}] Full Segment Elaboration should include the inline dual-beat separator '||'.")
        if "@" in elaboration or re.search(r"\bS\d{2,3}\b", elaboration):
            errors.append(f"[{seg_id}] Full Segment Elaboration leaked metadata (@TAG or segment ID).")
        if "⚠" in self_check or "warning" in self_check.lower():
            errors.append(f"[{seg_id}] Integrity Self-Check column still contains unresolved warning: {self_check}")

        if stage == "g4":
            if video_prompt in {"", "[None]", "None", "[TBD]"}:
                errors.append(f"[{seg_id}] Sheet1 Col 34 (Full Video Generation Prompt) is not filled yet!")
            else:
                baked = budget_mod.find_baked_transition_violations(video_prompt)
                if baked:
                    errors.append(
                        f"[{seg_id}] Video prompt forbids baked-in post transitions / black frames {baked} "
                        "(AI video generators must output clean native footage; all transitions belong in post-production)!"
                    )
                leak_m = LEAKAGE_RE.search(video_prompt)
                if leak_m:
                    errors.append(
                        f"[{seg_id}] Video prompt contains banned cross-shot context leakage '{leak_m.group(0)}'!"
                    )
                if "SD" in platform.upper() and len(video_prompt) < 700:
                    warnings.append(
                        f"[{seg_id}] Seedance 2.5 video prompt is only {len(video_prompt)} chars (< 700), "
                        "risking stripped-down shorthand; verify all 10-12 cinematic blocks from Skill 05."
                    )
                elif len(video_prompt) > 3500:
                    errors.append(
                        f"[{seg_id}] Video prompt exceeds Seedance English hard cap ({len(video_prompt)} > 3500 chars)."
                    )
            if acting_guide in {"", "[None]", "None", "[TBD]"} and "@HERO" in elem_tags:
                warnings.append(f"[{seg_id}] Character is on screen (@HERO) but In-Shot Acting Guidance (Col 33) is empty.")

        used_tags.update(_split_tags(scene_tag))
        used_tags.update(_split_tags(elem_tags))
        prev_outgoing = outgoing_state
        prev_sid = seg_id

    total_dur = sum(durations)
    if target_duration is not None and abs(total_dur - target_duration) > 0.5:
        errors.append(
            f"Total duration sum={total_dur:.2f}s differs from target {target_duration:.2f}s by more than +/-0.5s."
        )

    if len(durations) >= 4:
        distinct = len(set(durations))
        counts = Counter(durations)
        max_ratio = max(counts.values()) / len(durations)
        if distinct < 3:
            errors.append(f"Insufficient duration variety: only {distinct} distinct duration(s) (requires >= 3).")
        if max_ratio >= 0.40:
            errors.append(f"Single duration dominates too heavily: {max_ratio:.1%} >= 40%.")

    # Cross-sheet @TAG orphan & T2I richness checks (Sheets 2-5)
    defined_tags: set[str] = set()
    t2i_col_map = {1: 7, 2: 5, 3: 4, 4: 3}  # 0-based T2I prompt column in Sheet 2..5
    for s_idx in range(1, 5):
        ws = wb.worksheets[s_idx]
        for r_idx, row in enumerate(list(ws.iter_rows(values_only=True))[1:], start=2):
            if not row or not row[0]:
                continue
            tag = str(row[0]).strip()
            if tag == "[None]":
                continue
            if tag.startswith("@"):
                defined_tags.add(tag)
            if stage in {"g3", "g4"} and s_idx in {1, 2, 3}:
                t2i_idx = t2i_col_map[s_idx]
                t2i_val = str(row[t2i_idx] or "").strip() if len(row) > t2i_idx else ""
                if t2i_val in {"", "[None]", "None", "[TBD]"} or len(t2i_val) < 180:
                    errors.append(
                        f"Sheet{s_idx+1} R{r_idx} ({tag}) 'Universal High-Detail T2I Prompt' is missing or too short "
                        f"({len(t2i_val)} chars, requires >= 180 chars for English)."
                    )

    orphan_defined = defined_tags - used_tags
    orphan_used = used_tags - defined_tags
    if orphan_defined:
        errors.append(f"Orphan @TAG(s) defined in asset sheets but unused in Sheet1: {sorted(orphan_defined)}")
    if orphan_used:
        errors.append(f"Orphan @TAG(s) referenced in Sheet1 but missing from asset sheets: {sorted(orphan_used)}")

    # Sheet 6 seams
    ws6_rows = [r for r in list(wb.worksheets[5].iter_rows(values_only=True))[1:] if any(r)]
    expected_seams = max(len(durations) - 1, 0)
    if len(ws6_rows) != expected_seams:
        errors.append(f"Sheet6 seam count={len(ws6_rows)}, must match exact {expected_seams} adjacent cut seams.")

    # Sheet 7 score & composer check
    ws7_rows = [r for r in list(wb.worksheets[6].iter_rows(values_only=True))[1:] if any(r)]
    if stage in {"g3", "g4"}:
        if not ws7_rows:
            errors.append("Sheet7 Score Plan & Instrumental Prompts cannot be empty.")
        else:
            all_s7_prompts = [
                str(r[6]).strip()
                for r in ws7_rows
                if len(r) > 6 and r[6] and str(r[6]).strip() not in {"[None]", "None", "[TBD]", ""}
            ]
            if not all_s7_prompts:
                warnings.append("Sheet7 has no Suno/Udio instrumental prompts filled yet.")
            for p_idx, mp in enumerate(all_s7_prompts, start=1):
                if not re.search(r"\binstrumental\b|no\s+vocals?", mp, re.I):
                    errors.append(f"Sheet7 prompt #{p_idx} is missing mandatory 'instrumental' / 'no vocals' marker.")
                for cname in BANNED_COMPOSERS:
                    if re.search(re.escape(cname), mp, re.I):
                        errors.append(f"Sheet7 prompt #{p_idx} contains banned real composer name '{cname}'!")

    # Sheet 8 script & empty-shot coverage check
    ws8_rows = [r for r in list(wb.worksheets[7].iter_rows(values_only=True))[1:] if any(r)]
    if not ws8_rows:
        errors.append("Sheet8 'Script & Empty-Shot Coverage Audit' cannot be empty.")
    else:
        e_count = 0
        for r_idx, r in enumerate(ws8_rows, start=2):
            eid = str(r[0] or "").strip()
            ecat = str(r[1] or "").strip()
            seg_map = str(r[3] or "").strip()
            cov_status = str(r[4] or "").strip()
            if eid.upper().startswith("E") or any(k in ecat.lower() for k in ("empty", "atmosphere", "breathing")):
                e_count += 1
            if seg_map in {"", "[None]", "None", "-"} and not any(
                k in cov_status.lower() for k in ("omit", "cut", "dropped", "removed")
            ):
                errors.append(f"Sheet8 R{r_idx} ({eid}) has no mapped segment ID(s)!")
            if any(k in cov_status.lower() for k in ("tbd", "missing", "⚠")):
                errors.append(f"Sheet8 R{r_idx} ({eid}) has unresolved coverage warning: {cov_status}")
        if e_count == 0:
            warnings.append(
                "Sheet8 detected no E001... empty-shot/atmosphere elements; "
                "Chief Director must verify environmental breathing shots were not stripped!"
            )

    return {
        "passed": len(errors) == 0,
        "stage": stage,
        "segment_count": len(durations),
        "total_duration_s": round(total_dur, 2),
        "distinct_durations": len(set(durations)),
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the 8-Sheet Master AI Film Production XLSX workbook.")
    parser.add_argument("xlsx", help="Path to Master .xlsx workbook")
    parser.add_argument("--target-duration", type=float, default=None, help="Target total runtime (seconds)")
    parser.add_argument("--min-duration", type=float, default=4.0, help="Minimum segment duration in seconds (default 4.0)")
    parser.add_argument(
        "--allow-30s-longtake",
        action="store_true",
        default=True,
        help="Compatibility flag: 4-30s range is enabled by default",
    )
    parser.add_argument(
        "--stage",
        default="g4",
        choices=["g2", "g3", "g4"],
        help="Gate stage (g2=shot skeleton, g3=with assets & score, g4=full check incl. video prompts)",
    )
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args()

    res = validate_master_xlsx(
        Path(args.xlsx),
        args.target_duration,
        args.allow_30s_longtake,
        args.stage,
        args.min_duration,
    )
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if res["passed"] else "FAIL"
        print(
            f"[{status}] Stage={res['stage']} | Segments={res.get('segment_count', 0)} "
            f"| Total={res.get('total_duration_s', 0)}s | Errors={len(res['errors'])}"
        )
        for e in res["errors"]:
            print("  ERROR:", e)
        for w in res["warnings"]:
            print("  WARN:", w)
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
