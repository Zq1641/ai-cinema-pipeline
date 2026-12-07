#!/usr/bin/env python3
"""Validate Blender 3D Color-Coded Lit EEVEE Previs specification JSON (v3.1)."""

import argparse
import json
import math
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = [
    "segment_id",
    "duration_s",
    "fps",
    "frame_start",
    "frame_end",
    "aspect_ratio",
    "lens_mm",
    "fov_deg",
    "depth_layers",
    "actors",
    "camera",
    "render_engine",
    "output_video_path",
]

RECOMMENDED_LIT_ENGINES = {"BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"}


def _norm_prop(p: object) -> str:
    if isinstance(p, str):
        return p.strip()
    if isinstance(p, dict):
        return str(p.get("prop_tag") or p.get("name") or "").strip()
    return str(p).strip()


def validate_previs(spec: dict, ledger_path: Path | None = None) -> dict:
    errors: list[str] = []
    warnings: list[str] = []

    for f in REQUIRED_FIELDS:
        if f not in spec:
            errors.append(f"缺少必填字段: {f}")

    if errors:
        return {"passed": False, "errors": errors, "warnings": warnings}

    sid = str(spec["segment_id"]).strip()
    try:
        dur = float(spec["duration_s"])
        fps = float(spec["fps"])
        f_start = int(spec["frame_start"])
        f_end = int(spec["frame_end"])
        if dur <= 0 or fps <= 0:
            errors.append(f"[{sid}] duration_s 与 fps 必须大于 0。")
        else:
            actual_frames = f_end - f_start + 1
            expected_frames = round(dur * fps)
            if abs(actual_frames - expected_frames) > 1:
                errors.append(
                    f"[{sid}] 帧数不匹配：frame_end - frame_start + 1 = {actual_frames}，"
                    f"但 duration_s({dur}) * fps({fps}) = {expected_frames}（容差 ±1 帧）。"
                )
    except (TypeError, ValueError) as exc:
        errors.append(f"[{sid}] 时长或帧范围数值非法: {exc}")

    try:
        lens_mm = float(spec["lens_mm"])
        fov_deg = float(spec["fov_deg"])
        if lens_mm <= 0:
            errors.append(f"[{sid}] lens_mm 必须大于 0。")
        else:
            expected_fov = 2.0 * math.atan(43.2666 / (2.0 * lens_mm)) * 180.0 / math.pi
            if abs(expected_fov - fov_deg) > 8.0:
                errors.append(
                    f"[{sid}] 焦段与 FOV 不一致：{lens_mm}mm（36mm 全画幅）对应对角线 FOV ≈ {expected_fov:.1f}°，"
                    f"与声明的 {fov_deg}° 相差超过 ±8°。"
                )
    except (TypeError, ValueError) as exc:
        errors.append(f"[{sid}] lens_mm 或 fov_deg 非法: {exc}")

    depth = spec.get("depth_layers", {})
    if not isinstance(depth, dict):
        errors.append(f"[{sid}] depth_layers 必须为包含 foreground/midground/background 的对象。")
    else:
        for layer in ("foreground", "midground", "background"):
            if not depth.get(layer):
                errors.append(f"[{sid}] depth_layers 缺少 '{layer}' 景别层次安排。")

    actors = spec.get("actors", [])
    if not isinstance(actors, list) or not actors:
        warnings.append(f"[{sid}] actors 列表为空（若为纯环境空镜请忽略，否则请补充走位起止坐标）。")
    else:
        for idx, act in enumerate(actors):
            if not isinstance(act, dict):
                errors.append(f"[{sid}] actors[{idx}] 必须为对象。")
                continue
            for k in ("tag", "start_pos", "end_pos"):
                if k not in act:
                    errors.append(f"[{sid}] actors[{idx}] 缺少 '{k}'。")

    cam = spec.get("camera", {})
    if not isinstance(cam, dict):
        errors.append(f"[{sid}] camera 必须为对象。")
    else:
        for k in ("start_pos", "end_pos", "height_m", "movement_type", "interpolation"):
            if k not in cam:
                errors.append(f"[{sid}] camera 缺少 '{k}'。")

    engine = str(spec.get("render_engine", "")).strip().upper()
    if engine == "BLENDER_WORKBENCH":
        errors.append(
            f"[{sid}] v3.1 已禁止使用无光影纯灰 BLENDER_WORKBENCH（极易糊成一片）！请改用 BLENDER_EEVEE 或 BLENDER_EEVEE_NEXT 并布设分色材质与方向光。"
        )
    elif engine == "CYCLES":
        warnings.append(f"[{sid}] 检测到慢速渲染器 CYCLES：容易触发 3 分钟超时，强烈建议改用低采样 BLENDER_EEVEE / BLENDER_EEVEE_NEXT。")
    elif engine not in RECOMMENDED_LIT_ENGINES:
        errors.append(f"[{sid}] 不支持的 render_engine '{engine}'（必须使用 BLENDER_EEVEE 或 BLENDER_EEVEE_NEXT）。")

    if not spec.get("color_coded_materials"):
        warnings.append(f"[{sid}] 建议声明 color_coded_materials（高对比分色材质字典），避免主体与背景粘连。")
    if not spec.get("lighting"):
        warnings.append(f"[{sid}] 建议声明 lighting（主光/轮廓光坐标与方向），确保预演轮廓可读。")

    if ledger_path is not None:
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        seg = next((s for s in ledger.get("segments", []) if s.get("segment_id") == sid), None)
        if not seg:
            errors.append(f"[{sid}] 在连续性账本中未找到对应段号。")
        else:
            actor_tags = {str(a.get("tag", "")).strip() for a in actors if isinstance(a, dict)}
            for c_tag in seg.get("active_characters", []):
                if c_tag not in actor_tags:
                    errors.append(f"[{sid}] 账本同步失败：角色 {c_tag} 出场，但 Blender actors 中未建模。")
            actor_props: dict[str, str] = {}
            for a in actors:
                if isinstance(a, dict):
                    t = str(a.get("tag", "")).strip()
                    p_list = a.get("carried_props", [])
                    actor_props[t] = " ".join(_norm_prop(x) for x in p_list) if isinstance(p_list, list) else str(p_list)
            global_props = " ".join(_norm_prop(x) for x in spec.get("props", []))
            for c_tag, hand_info in seg.get("props_in_hands", {}).items():
                if isinstance(hand_info, dict):
                    for slot in ("left_hand", "right_hand", "both_hands"):
                        val = str(hand_info.get(slot, "")).strip()
                        if val and val.lower() not in {"none", "[none]", "空", "无"}:
                            keywords = [w for w in re.split(r"[\s_@()（）]+", val) if len(w) >= 2]
                            haystack = (actor_props.get(c_tag, "") + " " + global_props).lower()
                            if keywords and not any(k.lower() in haystack for k in keywords):
                                errors.append(
                                    f"[{sid}] 防穿帮缺失：{c_tag} 的 {slot} 持有 '{val}'，但 Blender carried_props/props 中未绑定该道具！"
                                )

    return {"passed": len(errors) == 0, "segment_id": sid, "errors": errors, "warnings": warnings}


def main() -> int:
    parser = argparse.ArgumentParser(description="校验 Blender 3D 分色有光影 EEVEE 预演参数规范。")
    parser.add_argument("spec", help="previs_spec.json 文件路径")
    parser.add_argument("--ledger", default=None, help="可选连续性账本路径")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    res = validate_previs(spec, Path(args.ledger) if args.ledger else None)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"[{'PASS' if res['passed'] else 'FAIL'}] {res.get('segment_id', '?')} | errors={len(res['errors'])} | warnings={len(res['warnings'])}")
        for e in res["errors"]:
            print("  ERROR:", e)
        for w in res["warnings"]:
            print("  WARN:", w)
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
