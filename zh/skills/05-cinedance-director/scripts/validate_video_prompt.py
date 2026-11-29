#!/usr/bin/env python3
"""Lint final video prompts against budgets, Higgsfield leaks, structure depth, optics, continuity, and previs."""

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

BUDGET_SCRIPT = Path(__file__).resolve().parents[2] / "00-cinema-pipeline" / "scripts" / "check_prompt_budget.py"
spec = importlib.util.spec_from_file_location("check_prompt_budget", BUDGET_SCRIPT)
budget_mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(budget_mod)

LEAKAGE_PATTERNS = [
    r"\bscene\s+\d+\b",
    r"\bprevious\s+shot\b",
    r"\blast\s+shot\b",
    r"\bas\s+above\b",
    r"\bsame\s+as\s+before\b",
    r"\bcontinues\s+from\b",
    r"上一场",
    r"上一镜",
    r"同前",
    r"如前所述",
    r"承接上镜",
    r"第\s*\d+\s*场",
]

BANNED_OPTICS_PATTERNS = [
    r"\b\d{2,3}\s?mm\b",
    r"\bf/\d(\.\d)?\b",
    r"\bISO\s*\d+\b",
    r"\bCooke\s*S4\b",
    r"\bMaster\s*Prime\b",
    r"\bHelios\b",
    r"\bSigma\b",
]

WEAK_SPATIAL_WORDS = [
    r"\bsomewhere\b",
    r"\bin\s+the\s+area\b",
    r"\bnearby\b",
    r"大约在附近",
    r"差不多在",
    r"某处",
]

CORE_STRUCTURE_GROUPS = [
    ("空间/首帧占位", r"(首帧|前景|中景|后景|空间布局)"),
    ("光学/FOV", r"(对角线|视角|FOV|\d+\s*(?:°|度))"),
    ("机位/运镜", r"(机位|运镜|固定|推|拉|摇|移|跟拍)"),
    ("物理/光影", r"(重力|物理|接触|主光|侧逆光|曝光|阴影)"),
    ("音频/台词", r"(无台词|台词|底噪|拟音|Foley|音频|静音)"),
]


def lint_video_prompt(
    text: str,
    platform: str,
    lang: str = "zh",
    ledger_path: Path | None = None,
    segment_id: str | None = None,
    previs_path: Path | None = None,
) -> dict:
    budget_res = budget_mod.evaluate_budget(text, platform, lang)
    errors: list[str] = []
    warnings: list[str] = []

    if budget_res["status"] == "FAIL_BRAND_LEAK":
        errors.append(budget_res["advice"])
    elif budget_res["status"] == "FAIL_OVER_CAP":
        errors.append(f"字数超限：{budget_res['char_count']} > 硬上限 {budget_res['hard_cap']}")
    elif budget_res["status"] != "PASS":
        warnings.append(budget_res["advice"])

    baked_transitions = budget_mod.find_baked_transition_violations(text)
    if baked_transitions:
        errors.append(
            f"禁止烘培后期转场/黑场 {baked_transitions}：AI 视频提示词只准生成纯净原生实拍素材，"
            f"严禁写入淡入淡出、叠化、黑场或软叠入/出画（全部转场交由后期人工判断）！"
        )

    for pat in LEAKAGE_PATTERNS:
        m = re.search(pat, text, re.I)
        if m:
            errors.append(f"上下文泄露禁忌词 '{m.group(0)}'：输出 Prompt 必须封口独立，不得引用上一镜或场号。")

    for pat in BANNED_OPTICS_PATTERNS:
        m = re.search(pat, text, re.I)
        if m:
            warnings.append(f"检测到传统镜头元数据 '{m.group(0)}'：建议改用对角线 FOV 度数 + 可观测光学结果。")

    for pat in WEAK_SPATIAL_WORDS:
        m = re.search(pat, text, re.I)
        if m:
            warnings.append(f"检测到模糊空间词 '{m.group(0)}'：请改为可测量距离/方位（如“距其1米内”“画面左侧三分之一”）。")

    if platform in {"seedance2.5", "magi2"} and lang == "zh":
        missing_groups = [label for label, pat in CORE_STRUCTURE_GROUPS if not re.search(pat, text, re.I)]
        if len(missing_groups) >= 2:
            errors.append(f"结构残缺（防 4 段流水账）：Seedance/MAGI-2 满血版缺少关键维度 {missing_groups}！")
        elif missing_groups:
            warnings.append(f"建议补全结构维度：{missing_groups}")

    if ledger_path and segment_id:
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        seg = next((s for s in ledger.get("segments", []) if s.get("segment_id") == segment_id), None)
        if not seg:
            errors.append(f"在连续性账本中未找到段号 {segment_id}。")
        else:
            for c_tag in seg.get("active_characters", []):
                if c_tag.startswith("@") and c_tag not in text:
                    errors.append(f"防穿帮缺失：账本要求出场角色 {c_tag}，但 Prompt 中未绑定。")
            loc_tag = seg.get("location_tag", "")
            if isinstance(loc_tag, str) and loc_tag.startswith("@") and loc_tag not in text:
                warnings.append(f"账本场景标签 {loc_tag} 未在 Prompt 中出现。")
            for c_tag, hand_info in seg.get("props_in_hands", {}).items():
                if isinstance(hand_info, dict):
                    for slot in ("left_hand", "right_hand", "both_hands"):
                        prop = str(hand_info.get(slot, "")).strip()
                        if prop and prop.lower() not in {"none", "[none]", "空", "无"}:
                            keywords = [w for w in re.split(r"[\s_@()（），,]+", prop) if len(w) >= 2]
                            if keywords and not any(k.lower() in text.lower() for k in keywords):
                                errors.append(f"防穿帮缺失：{c_tag} 的 {slot} 持有 '{prop}'，但 Prompt 中未体现！")

    if previs_path:
        previs = json.loads(previs_path.read_text(encoding="utf-8"))
        if not re.search(r"(@PREVIS|previs|预演|白模|参考视频|motion\s+reference|video\s+reference|V2V|视频生视频)", text, re.I):
            errors.append("按需 Blender V2V 缺失：已指定 --previs，但 Prompt 中未明确引用预演参考视频（如 @PREVIS_S05）。")
        if not re.search(r"(替换|质感|100%\s*匹配|replace|photoreal|100%\s*matches)", text, re.I):
            warnings.append("按需 Blender V2V 提醒：请明确声明“分色 3D 预演几何体 100% 替换为写实静帧资产”。")
        previs_fov = previs.get("fov_deg")
        if isinstance(previs_fov, (int, float)):
            fov_matches = [int(x) for x in re.findall(r"(?<!\d)(\d{1,3})\s*(?:°|-?\s*deg(?:ree)?s?|度)", text, re.I)]
            if fov_matches and not any(abs(f - float(previs_fov)) <= 8.0 for f in fov_matches):
                errors.append(
                    f"V2V 光学漂移：Blender 预演设定对角线 FOV={previs_fov}°，"
                    f"但视频 Prompt 中写了 {fov_matches}°（偏差超过 ±8°），必须完全匹配预演镜头！"
                )

    return {
        "passed": len(errors) == 0,
        "budget": budget_res,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="校验视频生成提示词的字数、结构完整度、去 Higgsfield 净化、封口与预演对齐。")
    parser.add_argument("--platform", required=True)
    parser.add_argument("--lang", default="zh", choices=["zh", "en"])
    parser.add_argument("--file", required=True)
    parser.add_argument("--ledger", default=None, help="可选账本 JSON 路径")
    parser.add_argument("--segment", default=None, help="对应段号，如 S02")
    parser.add_argument("--previs", default=None, help="可选按需 Blender previs_spec.json 路径")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    text = Path(args.file).read_text(encoding="utf-8")
    res = lint_video_prompt(
        text,
        args.platform,
        args.lang,
        Path(args.ledger) if args.ledger else None,
        args.segment,
        Path(args.previs) if args.previs else None,
    )
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"[{'PASS' if res['passed'] else 'FAIL'}] chars={res['budget']['char_count']}/{res['budget']['hard_cap']}")
        for e in res["errors"]:
            print("  ERROR:", e)
        for w in res["warnings"]:
            print("  WARN:", w)
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
