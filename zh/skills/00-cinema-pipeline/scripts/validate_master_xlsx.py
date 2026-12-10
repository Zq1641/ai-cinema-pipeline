#!/usr/bin/env python3
"""Unified validator for the 8-Sheet Master AI Film Production XLSX ({项目名}_AI制片总表.xlsx)."""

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

VALID_DIFFICULTIES = {"低", "中", "高"}
ALLOWED_PLATFORMS = {"SD", "KL", "H3", "MG2", "VEO", "SR2", "RW4"}
CONTINUOUS_RE = re.compile(r"(连续\s*0?s?|continuous|0s|无缝|即时)", re.I)
PROP_TAG_RE = re.compile(r"@PROP_[A-Z0-9_]+")
TAG_RE = re.compile(r"@[A-Z][A-Z0-9_]*")
SEG_RANGE_RE = re.compile(r"S(\d{2,3})([a-z]?)\s*[-~–—至到]+\s*S(\d{2,3})([a-z]?)", re.I)
SEG_SINGLE_RE = re.compile(r"\bS(\d{2,3}[a-z]?)\b", re.I)
LEAKAGE_RE = re.compile(r"(上一场|上一镜|同前|如前所述|承接上镜|第\s*\d+\s*场)")
LEGACY_CHAR_SHEET_RE = re.compile(
    r"(三视图|三张并排|三联照|3-view\s*turnaround|three[- ]view|three\s+side[- ]by[- ]side)",
    re.I,
)
VALID_CARD_LAYOUT_RE = re.compile(r"^(16:9六宫格|9:16四宫格|6grid_16_9|4grid_9_16|16:9\s*6-?grid|9:16\s*4-?grid)$", re.I)
BANNED_COMPOSERS = [
    "Hans Zimmer", "John Williams", "Howard Shore", "Danny Elfman",
    "Hildur Gudnadottir", "Hildur Guðnadóttir", "Ludwig Goransson", "Ludwig Göransson",
    "Daniel Pemberton", "Nicholas Britell", "Colin Stetson", "Jonny Greenwood",
    "Gustavo Santaolalla", "Ennio Morricone", "Joe Hisaishi", "Ryuichi Sakamoto",
    "Max Richter", "Trent Reznor", "Thomas Newman", "Alexandre Desplat",
    "汉斯·季默", "汉斯季默", "约翰·威廉姆斯", "久石让", "坂本龙一", "莫里康内",
]


def _split_tags(val: str) -> list[str]:
    return [t.strip() for t in re.split(r"[,，\s]+", val) if t.strip().startswith("@")]


def _parse_seg_refs(seg_str: str, all_seg_ids: list[str]) -> set[str]:
    if not seg_str or seg_str.strip().lower() in {"", "[none]", "none", "无", "-"}:
        return set()
    if re.search(r"(全片|\ball\b|\bfull\s*film\b)", seg_str, re.I):
        return set(all_seg_ids)
    matched: set[str] = set()
    for m in SEG_RANGE_RE.finditer(seg_str):
        lo, hi = sorted((int(m.group(1)), int(m.group(3))))
        for sid in all_seg_ids:
            sm = re.match(r"^S(\d{2,3})", sid, re.I)
            if sm and lo <= int(sm.group(1)) <= hi:
                matched.add(sid)
    for m in SEG_SINGLE_RE.finditer(seg_str):
        tok = f"S{m.group(1).upper()}"
        for sid in all_seg_ids:
            if sid.upper() == tok:
                matched.add(sid)
    return matched


def _extract_hand_props_from_text(state_text: str) -> set[str]:
    """Extract carried @PROP_ tags unless explicitly marked empty/exit."""
    tags = set()
    for line in re.split(r"[|｜;；]", state_text):
        low = line.lower()
        if any(kw in low for kw in ("none", "空手", "无道具", "离手", "放下", "丢弃", "放入")):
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
        errors.append(f"期望 8 个标准 Sheet，实际仅有 {len(wb.sheetnames)} 个: {wb.sheetnames}")
        return {"passed": False, "errors": errors, "warnings": warnings}

    # Global Higgsfield leak scan across ALL 8 sheets
    for s_idx, ws in enumerate(wb.worksheets, start=1):
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            for c_idx, val in enumerate(row, start=1):
                if isinstance(val, str):
                    leaks = budget_mod.find_higgsfield_leaks(val)
                    if leaks:
                        errors.append(f"Sheet{s_idx} R{r_idx}C{c_idx} 泄漏禁用平台标识 {leaks}！")

    # Sheet 1 checks
    ws1 = wb.worksheets[0]
    if ws1.freeze_panes != "A2":
        errors.append(f"Sheet1 必须冻结首行 (freeze_panes='A2')，当前为 {ws1.freeze_panes}")

    rows1 = list(ws1.iter_rows(values_only=True))
    if len(rows1) < 2:
        errors.append("Sheet1 缺少数据行。")
        return {"passed": False, "errors": errors, "warnings": warnings}

    header1 = [str(c) for c in rows1[0] if c is not None]
    if len(header1) != 35:
        errors.append(f"Sheet1 表头必须为 35 列，当前为 {len(header1)} 列。")

    durations: list[float] = []
    used_tags: set[str] = set()
    seg_records: list[tuple[str, str, str, str, str]] = []
    all_seg_ids: list[str] = []
    seg_ids_in_s1: set[str] = set()
    max_cap = 30.0 if allow_30s else 30.0
    prev_outgoing = ""
    prev_sid = ""

    for r_idx, row in enumerate(rows1[1:], start=2):
        cells = row[:35]
        if len(row) != 35 or any(v is None or str(v).strip() == "" for v in cells):
            errors.append(f"Sheet1 第 {r_idx} 行列数不为 35 或存在空单元格。")
            continue

        # Cols 1..32 must have zero raw newlines
        for c_idx in range(32):
            val = cells[c_idx]
            if isinstance(val, str) and ("\n" in val or "\r" in val):
                errors.append(f"Sheet1 第 {r_idx} 行第 {c_idx+1} 列包含禁止的换行符 \\n。")

        seg_id = str(cells[0]).strip()
        seg_ids_in_s1.add(seg_id)
        all_seg_ids.append(seg_id)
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
        shot_cat = str(cells[31]).strip()
        acting_guide = str(cells[32]).strip()
        video_prompt = str(cells[33]).strip()
        blender_previs = str(cells[34]).strip()

        if not re.match(r"^S\d{2,3}[a-z]?$", seg_id):
            errors.append(f"第 {r_idx} 行段号 '{seg_id}' 格式非法（应如 S01）。")
        if not re.match(r"^(\d{2}:)?\d{2}:\d{2}-(\d{2}:)?\d{2}:\d{2}$", timecode):
            errors.append(f"[{seg_id}] 时间码 '{timecode}' 格式非法（应为 mm:ss-mm:ss）。")

        dur: float | None = None
        try:
            dur = float(dur_raw)
            if dur < min_duration or dur > max_cap:
                errors.append(f"[{seg_id}] 时长 {dur}s 超出允许区间 [{min_duration:g}, {max_cap:g}]。")
            durations.append(dur)
        except (TypeError, ValueError):
            errors.append(f"[{seg_id}] 时长 '{dur_raw}' 不是有效数字。")

        if dur is not None and dur >= 15.0:
            if blender_previs in {"", "[None]", "无", "-", "[待填]"}:
                warnings.append(
                    f"[{seg_id}] 时长 {dur}s 属于长镜头/复杂镜头组（15–30s），强烈建议配合 07 Blender EEVEE 生成预演参考视频并锁入第 35 列。"
                )

        try:
            ei = int(float(emo_int))
            if not (1 <= ei <= 10):
                errors.append(f"[{seg_id}] 情绪强度 {ei} 必须在 1-10 之间。")
        except (TypeError, ValueError):
            errors.append(f"[{seg_id}] 情绪强度 '{emo_int}' 不是整数。")

        if diff not in VALID_DIFFICULTIES:
            errors.append(f"[{seg_id}] AI生成难度 '{diff}' 非法（必须为 低/中/高）。")
        if diff == "高" and downgrade.lower() in {"[none]", "none", "无", "-"}:
            errors.append(f"[{seg_id}] 高难度片段必须填写降级方案。")

        if not any(p in platform.upper() for p in ALLOWED_PLATFORMS):
            errors.append(f"[{seg_id}] 生成平台 '{platform}' 缺少有效平台标识（SD/KL/H3/MG2/VEO/SR2/RW4）。")

        if incoming_state in {"", "[None]"} or outgoing_state in {"", "[None]"}:
            errors.append(f"[{seg_id}] 承接状态(Incoming)与交出状态(Outgoing)不能为空。")

        # Cross-segment continuous hand-prop check
        if prev_sid and CONTINUOUS_RE.search(incoming_state):
            prev_props = _extract_hand_props_from_text(prev_outgoing)
            curr_props = _extract_hand_props_from_text(incoming_state)
            dropped = prev_props - curr_props
            if dropped and not re.search(r"(离手|放下|交接|放入|丢弃|prop_exit)", incoming_state, re.I):
                errors.append(
                    f"[{prev_sid} -> {seg_id}] 防穿帮拦截 DROPPED_PROP：{prev_sid} 交出手部道具 {sorted(dropped)}，"
                    f"连续进入 {seg_id} 的承接状态中消失且未注明离手事件！"
                )

        if "||" not in elaboration:
            warnings.append(f"[{seg_id}] 完整段落细化建议包含内联双段分隔符 '||'。")
        if "@" in elaboration or re.search(r"\bS\d{2,3}\b", elaboration):
            errors.append(f"[{seg_id}] 完整段落细化列泄露了元数据（@TAG 或段号）。")
        if "⚠" in self_check:
            errors.append(f"[{seg_id}] 完整性自检列仍存在警告: {self_check}")

        if stage == "g4":
            if video_prompt in {"", "[None]", "[待填]"}:
                errors.append(f"[{seg_id}] Sheet1 第 34 列『完整视频生成提示词』尚未填写！")
            else:
                baked = budget_mod.find_baked_transition_violations(video_prompt)
                if baked:
                    errors.append(
                        f"[{seg_id}] 视频提示词禁止写入后期转场/黑场 {baked}（AI 生视频仅产出纯净原生素材，转场/叠化/黑场留待后期人工处理）！"
                    )
                leak_m = LEAKAGE_RE.search(video_prompt)
                if leak_m:
                    errors.append(f"[{seg_id}] 视频提示词存在上下文泄露禁忌词 '{leak_m.group(0)}'！")
                if "SD" in platform.upper() and len(video_prompt) < 400:
                    warnings.append(f"[{seg_id}] Seedance 2.5 视频提示词仅 {len(video_prompt)} 字，疑似退化为简化流水账，请对照 05 补齐 10–12 段细节。")
            if acting_guide in {"", "[None]"} and "@HERO" in elem_tags:
                warnings.append(f"[{seg_id}] 有角色出场但『镜内表演指导』为空。")

        used_tags.update(_split_tags(scene_tag))
        used_tags.update(_split_tags(elem_tags))
        used_tags.update(t for t in TAG_RE.findall(video_prompt) if not t.startswith("@PREVIS_"))
        seg_records.append((seg_id, scene_tag, elem_tags, shot_cat, video_prompt))
        prev_outgoing = outgoing_state
        prev_sid = seg_id

    total_dur = sum(durations)
    if target_duration is not None and abs(total_dur - target_duration) > 0.5:
        errors.append(f"总时长求和={total_dur:.2f}s，与目标时长 {target_duration:.2f}s 误差超过 ±0.5s。")

    if len(durations) >= 4:
        distinct = len(set(durations))
        counts = Counter(durations)
        max_ratio = max(counts.values()) / len(durations)
        if distinct < 3:
            errors.append(f"时长多样性不足：全片仅有 {distinct} 种时长（要求 >= 3 种）。")
        if max_ratio >= 0.40:
            errors.append(f"单一时长占比过高：{max_ratio:.1%} >= 40%。")

    # Cross-sheet @TAG orphan, multi-state lineage, top-down @MAP_* floorplan, @ROUTE_* blocking route & T2I checks (Sheets 2-5)
    defined_tags: set[str] = set()
    parent_map: dict[str, list[str]] = {}
    map_tags: set[str] = set()
    route_rows: list[tuple[int, str, str, str]] = []
    loc_rows: list[tuple[int, str, str]] = []
    t2i_col_map = {1: 7, 2: 5, 3: 4, 4: 3}      # 0-based T2I prompt column in Sheet 2..5
    parent_col_map = {1: 11, 2: 8, 3: 7}        # 0-based Parent Asset @TAG column in Sheet 2..4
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
            p_idx = parent_col_map.get(s_idx)
            parents: list[str] = []
            if p_idx is not None and len(row) > p_idx and row[p_idx] is not None:
                p_raw = str(row[p_idx]).strip()
                if p_raw not in {"", "[None]", "无", "-"}:
                    parents = [t for t in TAG_RE.findall(p_raw)]
            if tag.startswith("@"):
                parent_map[tag] = parents
            t2i_val = ""
            t2i_idx = t2i_col_map[s_idx]
            if len(row) > t2i_idx and row[t2i_idx] is not None:
                t2i_val = str(row[t2i_idx]).strip()
            if s_idx == 2:
                segs_str = str(row[6]).strip() if len(row) > 6 and row[6] is not None else ""
                if tag.startswith("@MAP_"):
                    map_tags.add(tag)
                elif tag.startswith("@ROUTE_"):
                    route_rows.append((r_idx, tag, t2i_val, segs_str))
                elif tag.startswith("@LOC_"):
                    loc_rows.append((r_idx, tag, t2i_val))
            if s_idx == 1:
                card_layout = str(row[12]).strip() if len(row) > 12 and row[12] is not None else ""
                if not card_layout or card_layout in {"[None]", "-"}:
                    warnings.append(
                        f"Sheet2 R{r_idx} ({tag}) 建议填写第 13 列『资产卡版式(16:9六宫格/9:16四宫格)』。"
                    )
                elif not VALID_CARD_LAYOUT_RE.match(card_layout):
                    errors.append(
                        f"Sheet2 R{r_idx} ({tag}) 第 13 列『资产卡版式』值 '{card_layout}' 非法（须为 16:9六宫格 或 9:16四宫格）。"
                    )
            if stage in {"g3", "g4"} and s_idx in {1, 2, 3}:
                if t2i_val in {"", "[None]"} or len(t2i_val) < 80:
                    errors.append(
                        f"Sheet{s_idx+1} R{r_idx} ({tag}) 的『通用高细节文生图提示词』缺失或过短（当前 {len(t2i_val)} 字，要求 ≥80 字）。"
                    )
                elif s_idx == 1:
                    if LEGACY_CHAR_SHEET_RE.search(t2i_val):
                        errors.append(
                            f"Sheet2 R{r_idx} ({tag}) 提示词含已废除的旧版三视图描述！请改用 16:9六宫格 或 9:16四宫格人物资产卡。"
                        )
                    has_6grid = bool(re.search(r"(六宫格|6-?grid|6grid)", t2i_val, re.I))
                    has_4grid = bool(re.search(r"(四宫格|4-?grid|4grid)", t2i_val, re.I))
                    if not (has_6grid or has_4grid):
                        errors.append(
                            f"Sheet2 R{r_idx} ({tag}) 人物资产卡提示词未写明『六宫格』或『四宫格』布局！"
                        )
                    elif card_layout and re.search(r"(9:16|四宫格|4grid|4-?grid)", card_layout, re.I) and has_6grid and not has_4grid:
                        errors.append(
                            f"Sheet2 R{r_idx} ({tag}) 版式列为 9:16四宫格，但提示词正文写成了六宫格！"
                        )
                    elif card_layout and re.search(r"(16:9|六宫格|6grid|6-?grid)", card_layout, re.I) and has_4grid and not has_6grid:
                        errors.append(
                            f"Sheet2 R{r_idx} ({tag}) 版式列为 16:9六宫格，但提示词正文写成了四宫格！"
                        )
                    has_gray = bool(re.search(r"(灰|gray|grey)", t2i_val, re.I))
                    has_soft = bool(re.search(r"(面光|柔光|soft.*light)", t2i_val, re.I))
                    has_rim = bool(re.search(r"(轮廓光|rim\s*light|contour\s*light)", t2i_val, re.I))
                    if not (has_gray and has_soft and has_rim):
                        errors.append(
                            f"Sheet2 R{r_idx} ({tag}) 人物资产卡缺少强制影棚视觉锁（须写明：纯色中性中灰背景 + 柔和面光 + 清晰凌厉轮廓光）！"
                        )

    # Validate parent_tag links (no dangling refs, no cycles)
    for tag, plist in parent_map.items():
        for ptag in plist:
            if ptag not in defined_tags:
                errors.append(f"资产 {tag} 的『依赖基准TAG』引用了未定义资产 {ptag}！")
            if ptag == tag:
                errors.append(f"资产 {tag} 的『依赖基准TAG』禁止自引用。")

    visit_state: dict[str, int] = {}  # 0=unvisited, 1=visiting, 2=done

    def _has_cycle(node: str) -> bool:
        st = visit_state.get(node, 0)
        if st == 1:
            return True
        if st == 2:
            return False
        visit_state[node] = 1
        for ptag in parent_map.get(node, []):
            if ptag in defined_tags and _has_cycle(ptag):
                return True
        visit_state[node] = 2
        return False

    for tag in sorted(defined_tags):
        if visit_state.get(tag, 0) == 0 and _has_cycle(tag):
            errors.append(f"资产依赖链存在循环引用，请检查涉及 {tag} 的『依赖基准TAG』。")

    # Mandatory top-down vertical floorplan (@MAP_*) & per-scene protagonist route (@ROUTE_*) coverage
    def _resolve_map_ancestors(start_tag: str) -> set[str]:
        found: set[str] = set()
        seen: set[str] = set()
        q = [start_tag]
        while q:
            cur = q.pop(0)
            if cur in seen:
                continue
            seen.add(cur)
            for ptag in parent_map.get(cur, []):
                if ptag in map_tags:
                    found.add(ptag)
                if ptag in defined_tags:
                    q.append(ptag)
        return found

    loc_to_maps: dict[str, set[str]] = {}
    if loc_rows:
        if not map_tags:
            errors.append(
                "Sheet3 存在场景资产(@LOC_*)但缺少强制『垂直俯视图(场景道具位置指示图)』@MAP_* 资产行！请为每个独立物理场景规划对应的 @MAP_<LOC> 俯视图。"
            )
        for r_idx, loc_tag, loc_t2i in loc_rows:
            linked_maps = _resolve_map_ancestors(loc_tag)
            loc_to_maps[loc_tag] = linked_maps
            if map_tags and not linked_maps:
                errors.append(
                    f"Sheet3 R{r_idx} 场景 {loc_tag} 未在『依赖基准TAG』中绑定所属场景的垂直俯视图 @MAP_*（多场景需各自对应专属 @MAP_<LOC>）！"
                )
            elif stage in {"g3", "g4"} and linked_maps and not any(m in loc_t2i for m in linked_maps):
                errors.append(
                    f"Sheet3 R{r_idx} 场景 {loc_tag} 的文生图提示词未引用其空间俯视基准 {sorted(linked_maps)}！"
                )

    has_characters = any(t.startswith(("@HERO", "@CHAR_")) for t in defined_tags) or any(
        re.search(r"@(HERO|CHAR_)[A-Z0-9_]*", elem_tags + " " + vp)
        for _, _, elem_tags, _, vp in seg_records
    )
    route_to_maps: dict[str, set[str]] = {}
    route_to_segs: dict[str, set[str]] = {}
    if loc_rows and has_characters:
        if not route_rows:
            errors.append(
                "Sheet3 存在场景(@LOC_*)与角色资产但缺少强制『分场主角动线图(角色动线与道具互动路线图)』@ROUTE_* 资产行！请为每场戏规划 @ROUTE_<场次_场景>。"
            )
    for r_idx, route_tag, route_t2i, route_segs in route_rows:
        linked_maps = _resolve_map_ancestors(route_tag)
        route_to_maps[route_tag] = linked_maps
        parsed_segs = _parse_seg_refs(route_segs, all_seg_ids)
        route_to_segs[route_tag] = parsed_segs
        if map_tags and not linked_maps:
            errors.append(
                f"Sheet3 R{r_idx} 主角动线图 {route_tag} 未在『依赖基准TAG』中绑定所属场景的垂直俯视图 @MAP_*！"
            )
        elif stage in {"g3", "g4"} and linked_maps and not any(m in route_t2i for m in linked_maps):
            errors.append(
                f"Sheet3 R{r_idx} 主角动线图 {route_tag} 的文生图提示词未引用其空间俯视基准 {sorted(linked_maps)}！"
            )
        if stage in {"g2", "g3"} and (parsed_segs & seg_ids_in_s1):
            used_tags.add(route_tag)

    # Propagate usage upward through parent_tag lineage so floorplans & base parents aren't flagged as orphans
    expanded_used = set(used_tags)
    stack = list(used_tags)
    while stack:
        curr = stack.pop()
        for ptag in parent_map.get(curr, []):
            if ptag not in expanded_used:
                expanded_used.add(ptag)
                stack.append(ptag)

    if stage == "g4" and (loc_to_maps or route_rows):
        for seg_id, scene_tag, elem_tags, shot_cat, video_prompt in seg_records:
            if video_prompt in {"", "[None]", "[待填]"}:
                continue
            active_locs = [t for t in _split_tags(scene_tag) + _split_tags(elem_tags) if t in loc_to_maps and loc_to_maps[t]]
            needed_maps = {m for lt in active_locs for m in loc_to_maps[lt]}
            if needed_maps and not any(m in video_prompt for m in needed_maps):
                errors.append(
                    f"[{seg_id}] 视频生成提示词未绑定当前场景的垂直俯视图参考 {sorted(needed_maps)}（空间站位与道具陈设必须严格遵循俯视指示图）！"
                )
            if route_rows:
                has_char = bool(re.search(r"@(HERO|CHAR_)[A-Z0-9_]*", elem_tags + " " + video_prompt))
                explicit_routes = {rt for rt, segs in route_to_segs.items() if seg_id in segs}
                fallback_routes = {rt for rt, maps in route_to_maps.items() if maps & needed_maps}
                is_pure_empty = (not has_char) and any(k in shot_cat.lower() for k in ("空镜", "留白", "empty", "atmosphere", "pillow"))
                needed_routes = explicit_routes if explicit_routes else (fallback_routes if has_char else set())
                if needed_routes and not is_pure_empty and not any(rt in video_prompt for rt in needed_routes):
                    errors.append(
                        f"[{seg_id}] 视频生成提示词未引用当前场次的主角动线图 {sorted(needed_routes)}（角色运动轨迹与道具互动路线必须严格参考动线图）！"
                    )

    orphan_defined = defined_tags - expanded_used
    orphan_used = used_tags - defined_tags
    if orphan_defined:
        errors.append(f"资产表中存在未在 Sheet1 使用的孤立 @TAG: {sorted(orphan_defined)}")
    if orphan_used:
        errors.append(f"Sheet1 引用了未在资产表定义的 @TAG: {sorted(orphan_used)}")

    # Sheet 6 seams
    ws6_rows = [r for r in list(wb.worksheets[5].iter_rows(values_only=True))[1:] if any(r)]
    expected_seams = max(len(durations) - 1, 0)
    if len(ws6_rows) != expected_seams:
        errors.append(f"Sheet6 剪辑切点表行数={len(ws6_rows)}，应精确对应 {expected_seams} 处相邻接缝。")

    # Sheet 7 score & composer check
    ws7_rows = [r for r in list(wb.worksheets[6].iter_rows(values_only=True))[1:] if any(r)]
    if stage in {"g3", "g4"}:
        if not ws7_rows:
            errors.append("Sheet7 配乐方案与纯器乐提示词不能为空。")
        else:
            all_s7_prompts = [str(r[6]).strip() for r in ws7_rows if len(r) > 6 and r[6] and str(r[6]).strip() not in {"[None]", ""}]
            if not all_s7_prompts:
                warnings.append("Sheet7 暂未填写 Suno/Udio 纯器乐提示词。")
            for p_idx, mp in enumerate(all_s7_prompts, start=1):
                if not re.search(r"纯器乐|\binstrumental\b", mp, re.I):
                    errors.append(f"Sheet7 第 {p_idx} 条音乐提示词缺少强制『纯器乐 / instrumental』标记。")
                for cname in BANNED_COMPOSERS:
                    if re.search(re.escape(cname), mp, re.I):
                        errors.append(f"Sheet7 第 {p_idx} 条音乐提示词含禁止的真实作曲家姓名 '{cname}'！")

    # Sheet 8 script & empty-shot coverage check
    ws8_rows = [r for r in list(wb.worksheets[7].iter_rows(values_only=True))[1:] if any(r)]
    if not ws8_rows:
        errors.append("Sheet8『剧本要素与空镜覆盖核查表』不能为空。")
    else:
        e_count = 0
        for r_idx, r in enumerate(ws8_rows, start=2):
            eid = str(r[0] or "").strip()
            ecat = str(r[1] or "").strip()
            seg_map = str(r[3] or "").strip()
            cov_status = str(r[4] or "").strip()
            if eid.upper().startswith("E") or "空镜" in ecat or "氛围" in ecat:
                e_count += 1
            if seg_map in {"", "[None]", "-"} and "删" not in cov_status:
                errors.append(f"Sheet8 R{r_idx} ({eid}) 未落实落位段号！")
            if "⚠" in cov_status or "漏" in cov_status:
                errors.append(f"Sheet8 R{r_idx} ({eid}) 存在未解决覆盖警告: {cov_status}")
        if e_count == 0:
            warnings.append("Sheet8 未检测到 E001… 空镜与氛围要素条目，请总导演复核是否误删了剧本中的环境渲染与空镜！")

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
    parser = argparse.ArgumentParser(description="校验 8-Sheet《AI制片总表.xlsx》全表合规性。")
    parser.add_argument("xlsx", help="总表 .xlsx 文件路径")
    parser.add_argument("--target-duration", type=float, default=None, help="目标总时长（秒）")
    parser.add_argument("--min-duration", type=float, default=4.0, help="单段最小时长（秒，默认 4.0）")
    parser.add_argument("--allow-30s-longtake", action="store_true", default=True, help="兼容参数：当前默认已支持 4–30s")
    parser.add_argument("--stage", default="g4", choices=["g2", "g3", "g4"], help="验收关口（g2=分镜骨架, g3=含资产配乐, g4=含完整视频词全检）")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    res = validate_master_xlsx(Path(args.xlsx), args.target_duration, args.allow_30s_longtake, args.stage, args.min_duration)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if res["passed"] else "FAIL"
        print(f"[{status}] Stage={res['stage']} | Segments={res.get('segment_count', 0)} | Total={res.get('total_duration_s', 0)}s | Errors={len(res['errors'])}")
        for e in res["errors"]:
            print("  ERROR:", e)
        for w in res["warnings"]:
            print("  WARN:", w)
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
