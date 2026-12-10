#!/usr/bin/env python3
"""Compile the 8-Sheet Master AI Film Production XLSX into a 1:1 non-overlapping Infinite Canvas Execution Plan (JSON)."""

import argparse
import hashlib
import json
import re
import sys
from collections import deque
from pathlib import Path

from openpyxl import load_workbook

TAG_RE = re.compile(r"@[A-Z][A-Z0-9_]*")
SEG_RANGE_RE = re.compile(r"S(\d{2,3})([a-z]?)\s*[-~–—至到]+\s*S(\d{2,3})([a-z]?)", re.I)
SEG_SINGLE_RE = re.compile(r"\bS(\d{2,3}[a-z]?)\b", re.I)

CARD_W = 420
CARD_H = 340
COL_STEP = 560
ROW_STEP = 460
VIDEO_COL_STEP = 600
VIDEO_ROW_STEP = 500
LEFT_RIGHT_CORRIDOR = 960

ZONE_LABELS_ZH = {
    "zone_a_floorplans": "Zone A · 垂直俯视图与分场主角动线图（@MAP_* → @ROUTE_* 图生图链）",
    "zone_b_locations": "Zone B · 场景基准与多状态变体（图生图链）",
    "zone_c_characters": "Zone C · 人物资产卡（16:9六宫格 / 9:16四宫格 · 纯灰背景+柔和面光+凌厉轮廓光）",
    "zone_d_props_visuals": "Zone D · 道具与视觉元素多状态资产（图生图链）",
    "zone_e_audio": "Zone E · 影视配乐与纯净音效节点",
    "zone_f_videos": "Zone F · 视频分段与连线执行时间轴",
}

CHARACTER_CARD_PANELS = {
    "6grid_16_9": [
        ("P01_HEAD_FRONT", "head-front", "01 正面头部", "1:1"),
        ("P02_HEAD_LEFT", "head-left", "02 侧面头部", "1:1"),
        ("P03_HEAD_BACK", "head-back", "03 纯背面头部", "1:1"),
        ("P04_BODY_FRONT", "body-front", "04 正面无头身体", "2:3"),
        ("P05_BODY_LEFT", "body-left", "05 侧面无头身体", "2:3"),
        ("P06_BODY_BACK", "body-back", "06 纯背面无头身体", "2:3"),
    ],
    "4grid_9_16": [
        ("P01_HEAD_FRONT", "head-front", "01 正面头部", "1:1"),
        ("P02_HEAD_LEFT", "head-left", "02 侧面头部", "1:1"),
        ("P03_BODY_FRONT", "body-front", "03 正面无头身体", "2:3"),
        ("P04_BODY_BACK", "body-back", "04 纯背面无头身体", "2:3"),
    ],
}

PANEL_FRAMING_DESC_ZH = {
    "head-front": "1:1方形紧凑正面头部特写，头顶至下巴约占图高80%，保留自然脖子与少量肩根衣领",
    "head-left": "1:1方形紧凑侧面头部特写，整个人严格90度朝画面左，近肩遮远肩，头顶至下巴约占图高80%",
    "head-back": "1:1方形紧凑背面头部特写，相机在正后方，展现后脑、后颈与后领，头部约占图高80%",
    "body-front": "2:3竖幅正面无头身体照，上边界横穿下颌以下上颈部皮肤，下巴耳朵在画外，保留自然脖子至完整鞋底",
    "body-left": "2:3竖幅严格90度左侧无头身体照，上边界横穿上颈部皮肤，全身朝画面左，近肩遮远肩，保留脖子至完整鞋底",
    "body-back": "2:3竖幅纯背面无头身体照，上边界横穿后脑以下上颈部皮肤，保留自然后颈至完整鞋底",
}


def _clean(val: object) -> str:
    return "" if val is None else str(val).strip()


def _is_empty_marker(val: str) -> bool:
    return val.strip().lower() in {"", "[none]", "none", "[tbd]", "[待填]", "无", "-"}


def _normalize_card_layout(layout_raw: str, prompt_text: str = "") -> tuple[str, str, str, str]:
    """Return (layout_key, aspect_ratio, display_label, framing_template)."""
    combined = f"{layout_raw} {prompt_text}".lower()
    if any(k in combined for k in ("4grid", "9:16", "9/16", "四宫格", "4-grid", "4 grid")):
        return (
            "4grid_9_16",
            "9:16",
            "9:16四宫格",
            "03-lira-image/assets/framing/grid-4-9x16.png",
        )
    return (
        "6grid_16_9",
        "16:9",
        "16:9六宫格",
        "03-lira-image/assets/framing/grid-6-16x9.png",
    )


def _safe_slug(text: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._:-]+", "-", text).strip("-")
    if len(cleaned) < 4:
        cleaned = "proj-" + hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]
    return cleaned[:48]


def _make_idempotency_key(proj_slug: str, node_key: str, prompt: str) -> str:
    digest = hashlib.sha1(f"{node_key}:{prompt}".encode("utf-8")).hexdigest()[:10]
    safe_key = re.sub(r"[^A-Za-z0-9._:-]+", "", node_key) or "node"
    key = f"pony:{proj_slug}:{safe_key}:{digest}"
    return key[:255]


def _parse_segment_targets(section_str: str, all_seg_ids: list[str]) -> list[str]:
    if not section_str or _is_empty_marker(section_str):
        return []
    if re.search(r"(全片|\ball\b|\bfull\s*film\b)", section_str, re.I):
        return list(all_seg_ids)

    matched: list[str] = []
    seen: set[str] = set()
    for m in SEG_RANGE_RE.finditer(section_str):
        n1, n2 = int(m.group(1)), int(m.group(3))
        lo, hi = min(n1, n2), max(n1, n2)
        for sid in all_seg_ids:
            sm = re.match(r"^S(\d{2,3})", sid, re.I)
            if sm and lo <= int(sm.group(1)) <= hi and sid not in seen:
                matched.append(sid)
                seen.add(sid)

    for m in SEG_SINGLE_RE.finditer(section_str):
        tok = f"S{m.group(1).upper()}"
        for sid in all_seg_ids:
            if sid.upper() == tok and sid not in seen:
                matched.append(sid)
                seen.add(sid)

    return matched


def _layout_zone_forest(zone_nodes: list[dict], start_y: int) -> int:
    """Lay out trees/chains in a zone left-to-right with guaranteed zero AABB overlap. Returns next start_y."""
    if not zone_nodes:
        return start_y

    zone_keys = {n["node_key"] for n in zone_nodes}
    children_map: dict[str, list[str]] = {n["node_key"]: [] for n in zone_nodes}
    has_zone_parent: set[str] = set()

    for n in zone_nodes:
        in_zone_parents = [p for p in n["parent_tags"] if p in zone_keys and p != n["node_key"]]
        if in_zone_parents:
            primary_p = in_zone_parents[0]
            children_map[primary_p].append(n["node_key"])
            has_zone_parent.add(n["node_key"])

    roots = [n["node_key"] for n in zone_nodes if n["node_key"] not in has_zone_parent]
    node_by_key = {n["node_key"]: n for n in zone_nodes}

    row_cursor = 0
    max_y = start_y

    def _place(k: str, depth: int) -> None:
        nonlocal row_cursor, max_y
        y = start_y + row_cursor * ROW_STEP
        node_by_key[k]["x"] = depth * COL_STEP
        node_by_key[k]["y"] = y
        max_y = max(max_y, y)
        kids = children_map.get(k, [])
        for idx, ck in enumerate(kids):
            if idx > 0:
                row_cursor += 1
            _place(ck, depth + 1)

    for root in roots:
        _place(root, 0)
        row_cursor += 1

    return max_y + ROW_STEP


def build_canvas_plan(
    xlsx_path: Path,
    provider: str = "libtv",
    project_name: str | None = None,
    character_mode: str = "card",
) -> dict:
    wb = load_workbook(xlsx_path, data_only=True)
    if len(wb.sheetnames) != 8:
        raise ValueError(f"期望 8 个标准 Sheet，实际只有 {len(wb.sheetnames)} 个。")

    proj = project_name or xlsx_path.stem
    proj_slug = _safe_slug(proj)

    nodes: list[dict] = []
    node_map: dict[str, dict] = {}
    asset_tags_order: list[str] = []
    parent_lookup: dict[str, list[str]] = {}
    loc_to_maps: dict[str, list[str]] = {}

    def _register_node(node: dict) -> None:
        k = node["node_key"]
        if k in node_map:
            raise ValueError(f"检测到重复节点标识 '{k}'。")
        node_map[k] = node
        nodes.append(node)

    # 1. Sheet 3 Floorplans, Blocking Routes & Locations
    ws3_rows = list(wb.worksheets[2].iter_rows(values_only=True))[1:]
    zone_a_nodes: list[dict] = []
    zone_b_nodes: list[dict] = []
    route_seg_raw: dict[str, str] = {}
    for r_idx, row in enumerate(ws3_rows, start=2):
        if not row or not row[0]:
            continue
        tag = _clean(row[0])
        if _is_empty_marker(tag):
            continue
        loc_name = _clean(row[1])
        t2i_prompt = _clean(row[5]) if len(row) > 5 else ""
        segs_raw = _clean(row[6]) if len(row) > 6 else ""
        state_stage = _clean(row[7]) if len(row) > 7 and not _is_empty_marker(_clean(row[7])) else "基准态"
        parent_raw = _clean(row[8]) if len(row) > 8 else ""
        parents = [t for t in TAG_RE.findall(parent_raw) if t != tag] if not _is_empty_marker(parent_raw) else []
        if tag.startswith("@MAP_"):
            zone = "zone_a_floorplans"
            label_prefix = "俯视图"
        elif tag.startswith("@ROUTE_"):
            zone = "zone_a_floorplans"
            label_prefix = "动线图"
            route_seg_raw[tag] = segs_raw
        else:
            zone = "zone_b_locations"
            label_prefix = "场景"
        nd = {
            "node_key": tag,
            "source_sheet": "Sheet3",
            "source_row": r_idx,
            "display_name": f"{label_prefix} · {tag} · {loc_name} [{state_stage}]",
            "node_type": "image",
            "zone": zone,
            "state_stage": state_stage,
            "parent_tags": parents,
            "prompt": t2i_prompt,
            "input_node_keys": [],
            "prompt_tag_refs": {},
            "idempotency_key": _make_idempotency_key(proj_slug, tag, t2i_prompt),
            "card_w": CARD_W,
            "card_h": CARD_H,
            "x": 0,
            "y": 0,
        }
        _register_node(nd)
        asset_tags_order.append(tag)
        parent_lookup[tag] = parents
        if zone == "zone_a_floorplans":
            zone_a_nodes.append(nd)
        else:
            zone_b_nodes.append(nd)

    # 2. Sheet 2 Characters (16:9 6-Grid or 9:16 4-Grid Character Asset Card)
    ws2_rows = list(wb.worksheets[1].iter_rows(values_only=True))[1:]
    zone_c_nodes: list[dict] = []
    panel_count = 0
    for r_idx, row in enumerate(ws2_rows, start=2):
        if not row or not row[0]:
            continue
        tag = _clean(row[0])
        if _is_empty_marker(tag):
            continue
        cname = _clean(row[1])
        char_keywords = _clean(row[3]) if len(row) > 3 else ""
        char_detail = _clean(row[4]) if len(row) > 4 else ""
        t2i_prompt = _clean(row[7]) if len(row) > 7 else ""
        state_stage = _clean(row[10]) if len(row) > 10 and not _is_empty_marker(_clean(row[10])) else "基准态"
        parent_raw = _clean(row[11]) if len(row) > 11 else ""
        card_layout_raw = _clean(row[12]) if len(row) > 12 else ""
        parents = [t for t in TAG_RE.findall(parent_raw) if t != tag] if not _is_empty_marker(parent_raw) else []

        layout_key, aspect_ratio, layout_label, framing_tpl = _normalize_card_layout(card_layout_raw, t2i_prompt)
        panel_keys: list[str] = []

        if character_mode == "atomic":
            panel_specs = CHARACTER_CARD_PANELS[layout_key]
            for suffix, view_name, view_label, panel_ar in panel_specs:
                pkey = f"{tag}__{suffix}"
                panel_keys.append(pkey)
                panel_count += 1
                panel_prompt = (
                    f"画面中只有一名人物，主体只出现一次；一个连续摄影画面，一个固定相机视角。\n"
                    f"本次唯一视角：{view_label}。\n"
                    f"{PANEL_FRAMING_DESC_ZH[view_name]}。\n\n"
                    f"人物与造型设定：{cname}（{char_keywords}）。{char_detail}\n"
                    f"完全固定为纯色无缝中性中灰影棚背景，采用专业摄影棚人像摄影灯光（柔和细腻面光 + 清晰凌厉人物轮廓光）。"
                )
                pnd = {
                    "node_key": pkey,
                    "source_sheet": "Sheet2",
                    "source_row": r_idx,
                    "display_name": f"分格 · {tag} · {view_label} [{state_stage}]",
                    "node_type": "image",
                    "zone": "zone_c_characters",
                    "state_stage": state_stage,
                    "character_card_layout": layout_key,
                    "panel_view": view_name,
                    "aspect_ratio": panel_ar,
                    "framing_reference": f"03-lira-image/assets/framing/{view_name}.png",
                    "parent_tags": list(parents),
                    "prompt": panel_prompt,
                    "input_node_keys": [],
                    "prompt_tag_refs": {},
                    "idempotency_key": _make_idempotency_key(proj_slug, pkey, panel_prompt),
                    "card_w": CARD_W,
                    "card_h": CARD_H,
                    "x": 0,
                    "y": 0,
                }
                _register_node(pnd)
                asset_tags_order.append(pkey)
                parent_lookup[pkey] = list(parents)
                zone_c_nodes.append(pnd)

        combined_card_parents = panel_keys + parents
        nd = {
            "node_key": tag,
            "source_sheet": "Sheet2",
            "source_row": r_idx,
            "display_name": f"角色卡({layout_label}) · {tag} · {cname} [{state_stage}]",
            "node_type": "image",
            "zone": "zone_c_characters",
            "state_stage": state_stage,
            "character_card_layout": layout_key,
            "aspect_ratio": aspect_ratio,
            "framing_template": framing_tpl,
            "panel_node_keys": panel_keys,
            "parent_tags": combined_card_parents,
            "prompt": t2i_prompt,
            "input_node_keys": [],
            "prompt_tag_refs": {},
            "idempotency_key": _make_idempotency_key(proj_slug, tag, t2i_prompt),
            "card_w": CARD_W,
            "card_h": CARD_H,
            "x": 0,
            "y": 0,
        }
        _register_node(nd)
        asset_tags_order.append(tag)
        parent_lookup[tag] = combined_card_parents
        zone_c_nodes.append(nd)

    # 3. Sheet 4 Props/Vehicles & Sheet 5 Brand/Visual Elements
    zone_d_nodes: list[dict] = []
    ws4_rows = list(wb.worksheets[3].iter_rows(values_only=True))[1:]
    for r_idx, row in enumerate(ws4_rows, start=2):
        if not row or not row[0]:
            continue
        tag = _clean(row[0])
        if _is_empty_marker(tag):
            continue
        pname = _clean(row[1])
        t2i_prompt = _clean(row[4]) if len(row) > 4 else ""
        state_stage = _clean(row[6]) if len(row) > 6 and not _is_empty_marker(_clean(row[6])) else "基准态"
        parent_raw = _clean(row[7]) if len(row) > 7 else ""
        parents = [t for t in TAG_RE.findall(parent_raw) if t != tag] if not _is_empty_marker(parent_raw) else []
        nd = {
            "node_key": tag,
            "source_sheet": "Sheet4",
            "source_row": r_idx,
            "display_name": f"道具 · {tag} · {pname} [{state_stage}]",
            "node_type": "image",
            "zone": "zone_d_props_visuals",
            "state_stage": state_stage,
            "parent_tags": parents,
            "prompt": t2i_prompt,
            "input_node_keys": [],
            "prompt_tag_refs": {},
            "idempotency_key": _make_idempotency_key(proj_slug, tag, t2i_prompt),
            "card_w": CARD_W,
            "card_h": CARD_H,
            "x": 0,
            "y": 0,
        }
        _register_node(nd)
        asset_tags_order.append(tag)
        parent_lookup[tag] = parents
        zone_d_nodes.append(nd)

    ws5_rows = list(wb.worksheets[4].iter_rows(values_only=True))[1:]
    for r_idx, row in enumerate(ws5_rows, start=2):
        if not row or not row[0]:
            continue
        tag = _clean(row[0])
        if _is_empty_marker(tag):
            continue
        vname = _clean(row[1])
        t2i_prompt = _clean(row[3]) if len(row) > 3 else ""
        nd = {
            "node_key": tag,
            "source_sheet": "Sheet5",
            "source_row": r_idx,
            "display_name": f"视觉 · {tag} · {vname}",
            "node_type": "image",
            "zone": "zone_d_props_visuals",
            "state_stage": "基准态",
            "parent_tags": [],
            "prompt": t2i_prompt,
            "input_node_keys": [],
            "prompt_tag_refs": {},
            "idempotency_key": _make_idempotency_key(proj_slug, tag, t2i_prompt),
            "card_w": CARD_W,
            "card_h": CARD_H,
            "x": 0,
            "y": 0,
        }
        _register_node(nd)
        asset_tags_order.append(tag)
        parent_lookup[tag] = []
        zone_d_nodes.append(nd)

    # Resolve Sheet 3 @LOC_* -> @MAP_* ancestor mapping for automatic floorplan wiring
    map_tag_set = {n["node_key"] for n in zone_a_nodes if n["node_key"].startswith("@MAP_")}
    for nd in zone_b_nodes:
        found_maps: list[str] = []
        seen: set[str] = set()
        q = list(nd["parent_tags"])
        while q:
            cur = q.pop(0)
            if cur in seen:
                continue
            seen.add(cur)
            if cur in map_tag_set and cur not in found_maps:
                found_maps.append(cur)
            for up in parent_lookup.get(cur, []):
                q.append(up)
        for mtag in TAG_RE.findall(nd["prompt"]):
            if mtag in map_tag_set and mtag not in found_maps:
                found_maps.append(mtag)
        loc_to_maps[nd["node_key"]] = found_maps

    # Read Sheet 1 segment list first so Sheet 7 can resolve segment ranges accurately
    ws1_rows = list(wb.worksheets[0].iter_rows(values_only=True))[1:]
    valid_s1_rows: list[tuple[int, tuple]] = []
    all_seg_ids: list[str] = []
    for r_idx, row in enumerate(ws1_rows, start=2):
        if not row or not row[0]:
            continue
        sid = _clean(row[0])
        if _is_empty_marker(sid):
            continue
        valid_s1_rows.append((r_idx, row))
        all_seg_ids.append(sid)

    # Resolve Sheet 3 @ROUTE_* -> Sheet 1 segment mapping
    route_seg_links: dict[str, set[str]] = {}
    for rtag, seg_raw in route_seg_raw.items():
        for sid in _parse_segment_targets(seg_raw, all_seg_ids):
            route_seg_links.setdefault(sid, set()).add(rtag)

    # 4. Sheet 7 Audio / Score Prompts
    ws7_rows = list(wb.worksheets[6].iter_rows(values_only=True))[1:]
    zone_e_nodes: list[dict] = []
    audio_seg_links: dict[str, set[str]] = {}
    aud_counter = 0
    for r_idx, row in enumerate(ws7_rows, start=2):
        if not row or not any(row):
            continue
        section_range = _clean(row[0])
        music_prompt = _clean(row[6]) if len(row) > 6 else ""
        if _is_empty_marker(music_prompt):
            continue
        aud_counter += 1
        akey = f"AUD_{aud_counter:02d}"
        nd = {
            "node_key": akey,
            "source_sheet": "Sheet7",
            "source_row": r_idx,
            "display_name": f"音频 · {akey} · {section_range}",
            "node_type": "audio",
            "zone": "zone_e_audio",
            "state_stage": "纯器乐配乐",
            "parent_tags": [],
            "prompt": music_prompt,
            "input_node_keys": [],
            "prompt_tag_refs": {},
            "idempotency_key": _make_idempotency_key(proj_slug, akey, music_prompt),
            "card_w": CARD_W,
            "card_h": CARD_H,
            "x": 0,
            "y": 0,
        }
        _register_node(nd)
        zone_e_nodes.append(nd)
        targets = _parse_segment_targets(section_range, all_seg_ids)
        for sid in targets:
            audio_seg_links.setdefault(sid, set()).add(akey)

    # 5. Build asset edges (I2I / Floorplan / Route / Character Card Panels)
    zone_f_nodes: list[dict] = []
    edges: list[dict] = []

    for tag in asset_tags_order:
        nd = node_map[tag]
        seen_in: set[str] = set()
        combined_parents = list(nd["parent_tags"])
        if nd["zone"] == "zone_b_locations" or tag.startswith("@ROUTE_"):
            for mt in TAG_RE.findall(nd["prompt"]):
                if mt in map_tag_set and mt not in combined_parents:
                    combined_parents.append(mt)
        for ptag in combined_parents:
            if ptag not in node_map:
                raise ValueError(f"资产 {tag} 的依赖标签 {ptag} 在总表中未定义！")
            if ptag == tag or ptag in seen_in:
                continue
            seen_in.add(ptag)
            nd["input_node_keys"].append(ptag)
            nd["prompt_tag_refs"][ptag] = ptag
            if ptag.startswith("@MAP_") and tag.startswith("@ROUTE_"):
                edge_kind = "floorplan_to_route"
            elif ptag.startswith("@MAP_"):
                edge_kind = "floorplan_to_location"
            elif "__P0" in ptag and not ("__P0" in tag):
                edge_kind = "panel_to_character_card"
            else:
                edge_kind = "i2i_state_variant"
            edges.append({"source": ptag, "target": tag, "kind": edge_kind, "binding": "left / {{Node <id>}}"})

    # 6. Sheet 1 Video Shot Segments
    for r_idx, row in valid_s1_rows:
        sid = _clean(row[0])
        dur = _clean(row[2])
        scene_tag_col = _clean(row[5])
        elem_tag_col = _clean(row[6])
        shot_cat = _clean(row[31]) if len(row) > 31 else "剧情"
        video_prompt = _clean(row[33]) if len(row) > 33 else ""
        if _is_empty_marker(video_prompt):
            raise ValueError(f"Sheet1 第 {r_idx} 行 ({sid}) 缺少第 34 列『完整视频生成提示词』，无法生成画布视频节点！")

        raw_tags = (
            TAG_RE.findall(scene_tag_col)
            + TAG_RE.findall(elem_tag_col)
            + TAG_RE.findall(video_prompt)
        )
        ordered_refs: list[str] = []
        ref_set: set[str] = set()
        for t in raw_tags:
            if t.startswith("@PREVIS_"):
                continue
            if t in node_map and t not in ref_set:
                ordered_refs.append(t)
                ref_set.add(t)
                if t in loc_to_maps:
                    for mt in loc_to_maps[t]:
                        if mt in node_map and mt not in ref_set:
                            ordered_refs.append(mt)
                            ref_set.add(mt)

        for rtag in sorted(route_seg_links.get(sid, set())):
            if rtag in node_map and rtag not in ref_set:
                ordered_refs.append(rtag)
                ref_set.add(rtag)

        matched_audio = sorted(audio_seg_links.get(sid, set()))
        full_inputs = ordered_refs + matched_audio

        nd = {
            "node_key": sid,
            "source_sheet": "Sheet1",
            "source_row": r_idx,
            "display_name": f"视频 · {sid} ({dur}s · {shot_cat})",
            "node_type": "video",
            "zone": "zone_f_videos",
            "state_stage": shot_cat,
            "parent_tags": [],
            "prompt": video_prompt,
            "input_node_keys": full_inputs,
            "prompt_tag_refs": {t: t for t in ordered_refs},
            "idempotency_key": _make_idempotency_key(proj_slug, sid, video_prompt),
            "card_w": CARD_W,
            "card_h": CARD_H,
            "x": 0,
            "y": 0,
        }
        _register_node(nd)
        zone_f_nodes.append(nd)

        for t in ordered_refs:
            if t.startswith("@MAP_"):
                ekind = "floorplan_to_video"
            elif t.startswith("@ROUTE_"):
                ekind = "route_to_video"
            else:
                ekind = "asset_to_video"
            edges.append({"source": t, "target": sid, "kind": ekind, "binding": "referenceImageNodes / {{Node <id>}}"})
        for akey in matched_audio:
            edges.append({"source": akey, "target": sid, "kind": "audio_to_video", "binding": "referenceAudioNodes / left"})

    # 7. Topological creation_order (Kahn's algorithm)
    in_degree = {n["node_key"]: 0 for n in nodes}
    adj: dict[str, list[str]] = {n["node_key"]: [] for n in nodes}
    for e in edges:
        adj[e["source"]].append(e["target"])
        in_degree[e["target"]] += 1

    queue = deque([n["node_key"] for n in nodes if in_degree[n["node_key"]] == 0])
    creation_order: list[str] = []
    while queue:
        cur = queue.popleft()
        creation_order.append(cur)
        for nxt in adj[cur]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)

    if len(creation_order) != len(nodes):
        raise ValueError("画布节点依赖图存在环路，无法生成拓扑建点顺序！")

    # 8. Non-overlapping coordinates across Zones A..F
    cur_y = 0
    cur_y = _layout_zone_forest(zone_a_nodes, cur_y)
    cur_y = _layout_zone_forest(zone_b_nodes, cur_y)
    cur_y = _layout_zone_forest(zone_c_nodes, cur_y)
    cur_y = _layout_zone_forest(zone_d_nodes, cur_y)

    if zone_e_nodes:
        cols_per_row = 4
        for idx, nd in enumerate(zone_e_nodes):
            nd["x"] = (idx % cols_per_row) * COL_STEP
            nd["y"] = cur_y + (idx // cols_per_row) * ROW_STEP

    left_nodes = zone_a_nodes + zone_b_nodes + zone_c_nodes + zone_d_nodes + zone_e_nodes
    max_left_x = max((n["x"] for n in left_nodes), default=-LEFT_RIGHT_CORRIDOR)
    video_origin_x = max_left_x + LEFT_RIGHT_CORRIDOR

    for idx, nd in enumerate(zone_f_nodes):
        nd["x"] = video_origin_x + (idx % 4) * VIDEO_COL_STEP
        nd["y"] = (idx // 4) * VIDEO_ROW_STEP

    groups = []
    for zkey in [
        "zone_a_floorplans",
        "zone_b_locations",
        "zone_c_characters",
        "zone_d_props_visuals",
        "zone_e_audio",
        "zone_f_videos",
    ]:
        zmembers = [n["node_key"] for n in nodes if n["zone"] == zkey]
        if zmembers:
            groups.append(
                {
                    "group_key": zkey,
                    "name": ZONE_LABELS_ZH[zkey],
                    "node_keys": zmembers,
                }
            )

    char_cards_count = len(zone_c_nodes) - panel_count
    return {
        "schema_version": "3.2",
        "character_mode": character_mode,
        "provider": provider,
        "project_name": proj,
        "source_xlsx": str(xlsx_path),
        "parity_summary": {
            "floorplans": sum(1 for n in zone_a_nodes if n["node_key"].startswith("@MAP_")),
            "route_maps": sum(1 for n in zone_a_nodes if n["node_key"].startswith("@ROUTE_")),
            "locations": len(zone_b_nodes),
            "characters": char_cards_count,
            "character_panels": panel_count,
            "props_and_visuals": len(zone_d_nodes),
            "audio": len(zone_e_nodes),
            "videos": len(zone_f_nodes),
            "total_nodes": len(nodes),
            "total_edges": len(edges),
        },
        "creation_order": creation_order,
        "nodes": nodes,
        "edges": edges,
        "groups": groups,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="从 8-Sheet《AI制片总表.xlsx》编译 1:1 零重叠无限画布执行图 JSON。")
    parser.add_argument("xlsx", help="总表 .xlsx 文件路径")
    parser.add_argument("--output", required=True, help="输出 canvas_plan.json 路径（建议放 /tmp/）")
    parser.add_argument("--provider", default="libtv", help="目标无限画布平台（默认 libtv）")
    parser.add_argument("--project-name", default=None, help="可选项目名覆盖")
    parser.add_argument(
        "--character-mode",
        choices=["card", "atomic"],
        default="card",
        help="人物资产建点模式：card=每行角色直出1张资产卡(默认)；atomic=每格独立生图再汇总连线",
    )
    args = parser.parse_args()

    plan = build_canvas_plan(
        Path(args.xlsx),
        provider=args.provider,
        project_name=args.project_name,
        character_mode=args.character_mode,
    )
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    p = plan["parity_summary"]
    print(
        f"[OK] Compiled canvas plan ({plan['provider']}, char_mode={plan['character_mode']}): "
        f"floorplans={p['floorplans']}, route_maps={p['route_maps']}, locations={p['locations']}, "
        f"characters={p['characters']} (panels={p['character_panels']}), "
        f"props_visuals={p['props_and_visuals']}, audio={p['audio']}, videos={p['videos']} | "
        f"total_nodes={p['total_nodes']}, edges={p['total_edges']} -> {out}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
