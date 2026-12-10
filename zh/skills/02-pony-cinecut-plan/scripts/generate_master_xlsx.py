#!/usr/bin/env python3
"""Generate the unified 8-Sheet Master AI Film Production XLSX ({项目名}_AI制片总表.xlsx)."""

import argparse
import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

SHEET_NAMES = [
    "Sheet1_分段作战与视频提示词总表",
    "Sheet2_角色资产与文生图提示词",
    "Sheet3_场景资产与文生图提示词",
    "Sheet4_道具载具资产与文生图提示词",
    "Sheet5_视觉品牌元素与文生图提示词",
    "Sheet6_剪辑切点与声画节奏表",
    "Sheet7_配乐方案与纯器乐提示词",
    "Sheet8_剧本要素与空镜覆盖核查表",
]

SHEET1_HEADERS = [
    "段号", "时间码", "时长(s)", "叙事功能", "公式来源", "场景TAG", "出场要素", "景别", "运镜", "镜头组配置",
    "画面内容", "首帧状态", "尾帧状态", "承接状态(Incoming)", "交出状态(Outgoing)", "情绪强度", "音乐节拍",
    "声音要点", "演员台词", "原剧本段落参照", "剧本要素对应", "导演删改压缩理由", "特效处理", "转场方式",
    "切点(Cut-Point)", "AI生成难度", "生成平台", "降级方案", "完整段落细化", "完整性自检", "备注",
    "镜头类型", "镜内表演指导(04)", "完整视频生成提示词(05)", "Blender亮点运镜控制词(07按需)",
]

SHEET2_HEADERS = [
    "@TAG", "名称", "年龄", "外貌关键词", "详细外貌与伤痕描述", "角色表演总档(04)", "锁定音色提示词(04)",
    "通用高细节文生图提示词(03)", "出现段落", "情绪弧线", "状态阶段/资产形态", "依赖基准TAG(图生图连线)",
    "资产卡版式(16:9六宫格/9:16四宫格)",
]

SHEET3_HEADERS = [
    "@TAG", "地点", "时间", "光影基调", "详细空间描述", "通用高细节文生图提示词(03)", "出现段落",
    "状态阶段/资产形态", "依赖基准TAG(图生图连线)",
]

SHEET4_HEADERS = [
    "@TAG", "名称", "类别", "外观与跨场状态演变", "通用高细节文生图提示词(03)", "出现段落",
    "状态阶段/资产形态", "依赖基准TAG(图生图连线)",
]

SHEET5_HEADERS = [
    "@TAG", "元素名称", "呈现规范", "通用高细节文生图提示词(03)", "出现段落",
]

SHEET6_HEADERS = [
    "接缝号", "前段→后段", "剪辑方式", "前段尾帧约束", "后段首帧约束",
    "切点(Cut-Point)", "轴线", "声音过渡(J/L-Cut)", "剪辑与氛围备注",
]

SHEET7_HEADERS = [
    "场次/段落区间", "起止时间", "情绪强度(1-10)", "反参考与配乐方向",
    "静音点(Silence Spot)", "Foley拟音与环境声设计", "Suno/Udio纯器乐安全提示词(06)",
]

SHEET8_HEADERS = [
    "要素编号(F/E)", "要素类别", "剧本原文摘录", "落位段号", "覆盖状态", "导演核查备注",
]


def _clean_cell(val: object, default: str = "[None]", strip_newlines: bool = True) -> object:
    if val is None:
        return default
    if isinstance(val, (int, float)):
        return val
    text = str(val).replace("\r\n", "\n").strip()
    if strip_newlines:
        text = text.replace("\n", " ")
    return text if text else default


def _style_header(ws, row_idx: int, col_count: int) -> None:
    fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    font = Font(bold=True, color="FFFFFF", size=11)
    for col in range(1, col_count + 1):
        cell = ws.cell(row=row_idx, column=col)
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def _auto_widths(ws, max_w: int = 56) -> None:
    for col in ws.columns:
        col_letter = col[0].column_letter
        longest = 10
        for c in col:
            val = str(c.value or "")
            first_line = max((len(line) for line in val.splitlines()), default=10)
            longest = max(longest, first_line)
            c.alignment = Alignment(vertical="top", wrap_text=True)
        ws.column_dimensions[col_letter].width = min(max(longest + 4, 12), max_w)


def _row_from_item(
    item: object,
    keys: list[str],
    allow_nl_indices: set[int] | None = None,
    defaults: dict[str, str] | None = None,
) -> list:
    allow_nl = allow_nl_indices or set()
    dmap = defaults or {}
    if isinstance(item, list):
        vals = [_clean_cell(v, "[None]", strip_newlines=(idx not in allow_nl)) for idx, v in enumerate(item)]
        while len(vals) < len(keys):
            k = keys[len(vals)]
            vals.append(dmap.get(k, "[None]"))
        return vals
    if isinstance(item, dict):
        return [
            _clean_cell(item.get(k, dmap.get(k, "[None]")), "[None]", strip_newlines=(idx not in allow_nl))
            for idx, k in enumerate(keys)
        ]
    raise TypeError("Row item must be list or dict.")


def build_master_xlsx(data: dict, output_path: Path) -> None:
    wb = Workbook()

    # Sheet 1 (35 cols)
    ws1 = wb.active
    ws1.title = SHEET_NAMES[0]
    ws1.append(SHEET1_HEADERS)
    ws1.freeze_panes = "A2"

    s1_keys = [
        "segment_id", "timecode", "duration_s", "narrative_function", "formula_source", "scene_tag",
        "active_elements", "shot_size", "camera_move", "shot_group_config", "visual_content",
        "first_frame_state", "end_frame_state", "incoming_state", "outgoing_state", "emotional_intensity",
        "music_beat", "audio_key_points", "actor_dialogue", "original_script_ref", "script_element_ids",
        "omission_reason", "special_effects", "transition_type", "cut_point",
        "ai_difficulty", "generation_platform", "downgrade_plan", "full_segment_elaboration",
        "integrity_check", "notes", "shot_category", "acting_guidance", "video_prompt", "blender_previs_prompt",
    ]
    # Allow newlines in cols 33..35 (0-based 32, 33, 34) for human readability of 12-section Seedance prompts
    for seg in data.get("segments", []):
        row = _row_from_item(seg, s1_keys, allow_nl_indices={32, 33, 34})
        if len(row) != 35:
            raise ValueError(f"Sheet1 行列数为 {len(row)}，期望严格 35 列。")
        ws1.append(row)
    _style_header(ws1, 1, len(SHEET1_HEADERS))
    _auto_widths(ws1)

    asset_defaults = {"state_stage": "基准态", "parent_tag": "[None]"}
    sheet2_defaults = {"state_stage": "基准态", "parent_tag": "[None]", "card_layout": "16:9六宫格"}
    sheet_specs = [
        (
            1, "characters", SHEET2_HEADERS,
            ["tag", "name", "age", "keywords", "detailed_description", "acting_master", "locked_voice", "t2i_prompt", "segments", "emotional_arc", "state_stage", "parent_tag", "card_layout"],
            {5, 7},
            sheet2_defaults,
        ),
        (
            2, "scenes", SHEET3_HEADERS,
            ["tag", "location", "time", "lighting", "detailed_description", "t2i_prompt", "segments", "state_stage", "parent_tag"],
            {5},
            asset_defaults,
        ),
        (
            3, "props", SHEET4_HEADERS,
            ["tag", "name", "category", "detailed_description", "t2i_prompt", "segments", "state_stage", "parent_tag"],
            {4},
            asset_defaults,
        ),
        (
            4, "brand_elements", SHEET5_HEADERS,
            ["tag", "element", "spec", "t2i_prompt", "segments"],
            {3},
            None,
        ),
        (
            5, "transitions", SHEET6_HEADERS,
            ["seam_id", "pair", "cut_type", "prev_end", "next_first", "cut_point", "axis", "audio_transition", "editor_notes"],
            set(),
            None,
        ),
        (
            6, "score_plan", SHEET7_HEADERS,
            ["section", "time_range", "intensity", "anti_ref_and_direction", "silence_spot", "foley_design", "music_prompt"],
            {6},
            None,
        ),
        (
            7, "coverage_audit", SHEET8_HEADERS,
            ["element_id", "category", "script_excerpt", "segment_ids", "status", "director_notes"],
            set(),
            None,
        ),
    ]

    for idx, data_key, headers, dict_keys, nl_cols, defaults in sheet_specs:
        ws = wb.create_sheet(title=SHEET_NAMES[idx])
        ws.append(headers)
        ws.freeze_panes = "A2"
        rows = data.get(data_key, [])
        if not rows and data_key in {"brand_elements"}:
            ws.append(["[None]"] * len(headers))
        else:
            for item in rows:
                r = _row_from_item(item, dict_keys, allow_nl_indices=nl_cols, defaults=defaults)
                if len(r) != len(headers):
                    raise ValueError(f"{SHEET_NAMES[idx]} 行列数为 {len(r)}，期望 {len(headers)}。")
                ws.append(r)
        _style_header(ws, 1, len(headers))
        _auto_widths(ws)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(output_path))


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 8-Sheet《AI制片总表.xlsx》。")
    parser.add_argument("--input", required=True, help="输入 JSON 文件路径")
    parser.add_argument("--output", required=True, help="输出 XLSX 文件路径")
    args = parser.parse_args()

    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    build_master_xlsx(payload, Path(args.output))
    print(f"Generated 8-Sheet Master XLSX -> {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
