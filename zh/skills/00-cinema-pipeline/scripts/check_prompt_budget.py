#!/usr/bin/env python3
"""Check AI generation prompt detail floor (unrestricted max length) and block Higgsfield product leaks."""

import argparse
import json
import re
import sys
from pathlib import Path

HIGGSFIELD_BANNED_RE = re.compile(
    r"\b(higgsfield|soul\s*2\.?0?|soul\s*cinema|soul\s*id|ai\s*cast|cinema\s*studio\s*ai\s*cast)\b",
    re.I,
)

# Mask explicit negation/prohibition clauses before scanning for baked-in transitions
BAKED_TRANSITION_NEGATION_RE = re.compile(
    r"(?i)(?:(?:严禁|禁止|不得|不要|不可|无任何|不含|杜绝|拒绝|切忌|避免|no\s+|without\s+|never\s+|avoid\s+)[^。；;！？!\n]*"
    r"|无(?:黑场软叠入画|黑场软叠出画|黑厂软叠入画|黑厂软叠出画|黑场叠化|软叠入画|软叠出画|淡入淡出|黑场淡入|黑场淡出|淡入|淡出|叠化|黑场|黑屏|渐隐|渐显|渐黑|转场|特效转场))"
)
BAKED_TRANSITION_RE = re.compile(
    r"(?:黑场软叠入画|黑场软叠出画|黑厂软叠入画|黑厂软叠出画|黑场叠化|软叠入画|软叠出画|"
    r"淡入淡出|黑场淡入|黑场淡出|淡入|淡出|叠化|黑场|黑屏|渐隐|渐显|渐黑|"
    r"白闪转场|闪白转场|划像转场|模糊转场|溶解转场|特效转场|转场|"
    r"\bfade\s*(?:in|out|to\s*black|from\s*black)\b|\bdip\s*to\s*black\b|"
    r"\bcross[\s-]*dissolve\b|\bdissolve\s*transition\b|\bwipe\s*transition\b)",
    re.I,
)

# Detail floors: (optimal_min, optimal_max=None, hard_cap=None) — unrestricted upper character length
BUDGETS = {
    "zh": {
        "seedance2.5": (900, None, None),
        "magi2": (900, None, None),
        "kling4": (500, None, None),
        "minimax_h3": (450, None, None),
        "veo3.1": (350, None, None),
        "sora2": (350, None, None),
        "runway4.5": (150, None, None),
        "seedream5.5": (250, None, None),
        "nbp": (250, None, None),
        "midjourney": (200, None, None),
        "gpt_image_2.6": (180, None, None),
        "flux2": (250, None, None),
        "suno": (90, None, None),
        "suno_compact": (50, None, None),
        "udio": (90, None, None),
        "acting_master": (220, None, None),
        "acting_scene": (90, None, None),
        "acting_voice": (35, None, None),
    },
    "en": {
        "seedance2.5": (1500, None, None),
        "magi2": (1500, None, None),
        "kling4": (900, None, None),
        "minimax_h3": (900, None, None),
        "veo3.1": (600, None, None),
        "sora2": (600, None, None),
        "runway4.5": (300, None, None),
        "seedream5.5": (450, None, None),
        "nbp": (450, None, None),
        "midjourney": (350, None, None),
        "gpt_image_2.6": (350, None, None),
        "flux2": (450, None, None),
        "suno": (180, None, None),
        "suno_compact": (100, None, None),
        "udio": (180, None, None),
        "acting_master": (650, None, None),
        "acting_scene": (280, None, None),
        "acting_voice": (100, None, None),
    },
}


def find_higgsfield_leaks(text: str) -> list[str]:
    return sorted({m.group(0) for m in HIGGSFIELD_BANNED_RE.finditer(text or "")})


def find_baked_transition_violations(text: str) -> list[str]:
    """Detect non-negated transition, dissolve, black-frame, or fade directives in AI video prompts."""
    if not text:
        return []
    masked = BAKED_TRANSITION_NEGATION_RE.sub(" ", text)
    return sorted({m.group(0) for m in BAKED_TRANSITION_RE.finditer(masked)})


def evaluate_budget(text: str, platform: str, lang: str = "zh") -> dict:
    clean = text.strip()
    char_count = len(clean)
    word_count = len(clean.split()) if clean else 0
    if lang not in BUDGETS or platform not in BUDGETS[lang]:
        raise ValueError(f"不支持的平台 '{platform}' 或语言 '{lang}'。")
    opt_min, opt_max, hard_cap = BUDGETS[lang][platform]

    brand_leaks = find_higgsfield_leaks(clean)
    if brand_leaks:
        status = "FAIL_BRAND_LEAK"
        advice = f"检测到严禁在交付物中出现的 Higgsfield 平台标识 {brand_leaks}，请立即清除！"
    elif char_count < opt_min:
        status = "WARN_UNDER_OPTIMAL"
        advice = f"低于推荐细节下限（{opt_min} 字符），请核查是否偷懒砍掉了运镜调度、表演微动、道具细节或光影物理锁。"
    else:
        status = "PASS"
        advice = "字符数已满足完整细节基准（不设上限），且零禁词泄漏。"

    return {
        "platform": platform,
        "lang": lang,
        "char_count": char_count,
        "word_count": word_count,
        "optimal_range": [opt_min, opt_max],
        "hard_cap": hard_cap,
        "brand_leaks": brand_leaks,
        "status": status,
        "advice": advice,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="校验提示词细节下限（不限字数上限）与去 Higgsfield 净化合规。")
    parser.add_argument("--platform", required=True, choices=sorted(BUDGETS["zh"].keys()))
    parser.add_argument("--lang", default="zh", choices=["zh", "en"])
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", help="提示词文本文件路径")
    group.add_argument("--text", help="直接传入提示词字符串")
    parser.add_argument("--json", action="store_true", help="输出 JSON 格式结果")
    args = parser.parse_args()

    text = Path(args.file).read_text(encoding="utf-8") if args.file else args.text
    res = evaluate_budget(text, args.platform, args.lang)

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(
            f"[{res['status']}] {res['platform']} ({res['lang']}) | chars={res['char_count']} "
            f"| min_floor={res['optimal_range'][0]} | hard_cap=不限字数"
        )
        print(f"Advice: {res['advice']}")

    return 1 if res["status"].startswith("FAIL") else 0


if __name__ == "__main__":
    sys.exit(main())
