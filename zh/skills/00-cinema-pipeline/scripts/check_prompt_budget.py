#!/usr/bin/env python3
"""Check AI generation prompt character budgets against 2026 limits and block Higgsfield product leaks."""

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

# Budgets: (optimal_min, optimal_max, hard_cap) in characters
BUDGETS = {
    "zh": {
        "seedance2.5": (900, 1800, 2500),
        "magi2": (900, 1900, 2600),
        "kling4": (500, 900, 1300),
        "minimax_h3": (450, 850, 1200),
        "veo3.1": (350, 650, 900),
        "sora2": (350, 650, 900),
        "runway4.5": (150, 400, 600),
        "seedream5.5": (250, 550, 800),
        "nbp": (250, 550, 800),
        "midjourney": (200, 550, 800),
        "gpt_image_2.6": (180, 450, 650),
        "flux2": (250, 550, 800),
        "suno": (90, 240, 450),
        "suno_compact": (50, 95, 120),
        "udio": (90, 240, 400),
        "acting_master": (220, 320, 380),
        "acting_scene": (90, 160, 200),
        "acting_voice": (35, 65, 80),
    },
    "en": {
        "seedance2.5": (1500, 2800, 3500),
        "magi2": (1500, 2900, 3800),
        "kling4": (900, 1600, 2100),
        "minimax_h3": (900, 1500, 2000),
        "veo3.1": (600, 1100, 1400),
        "sora2": (600, 1100, 1400),
        "runway4.5": (300, 700, 950),
        "seedream5.5": (450, 1100, 1500),
        "nbp": (450, 1100, 1500),
        "midjourney": (350, 1000, 1400),
        "gpt_image_2.6": (350, 900, 1200),
        "flux2": (450, 1000, 1400),
        "suno": (180, 450, 900),
        "suno_compact": (100, 175, 195),
        "udio": (180, 450, 800),
        "acting_master": (650, 1000, 1100),
        "acting_scene": (280, 480, 550),
        "acting_voice": (100, 190, 220),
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
    elif char_count > hard_cap:
        status = "FAIL_OVER_CAP"
        over_by = char_count - hard_cap
        advice = (
            f"超出硬上限 {over_by} 字符！请执行 4 级无损压缩（1删空洞形容词 → 2静态外貌退还参考图 → "
            f"3浓缩连续动作句式 → 4死守 @TAG/首帧/手部道具/FOV/光影五项底线）。"
        )
    elif char_count > opt_max:
        status = "WARN_OVER_OPTIMAL"
        over_by = char_count - opt_max
        advice = f"未超硬上限，但高于甜点区间 {over_by} 字符，建议微调修饰语防止后半段注意力稀释。"
    elif char_count < opt_min:
        status = "WARN_UNDER_OPTIMAL"
        advice = f"低于推荐甜点下限（{opt_min} 字符），请核查是否偷懒砍掉了空间细节、眼神微动或光影物理锁。"
    else:
        status = "PASS"
        advice = "字符数处于最佳满血甜点区间，且零禁词泄漏。"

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
    parser = argparse.ArgumentParser(description="校验提示词字数甜点区间、硬上限与去 Higgsfield 净化合规。")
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
            f"| optimal={res['optimal_range']} | hard_cap={res['hard_cap']}"
        )
        print(f"Advice: {res['advice']}")

    return 1 if res["status"].startswith("FAIL") else 0


if __name__ == "__main__":
    sys.exit(main())
