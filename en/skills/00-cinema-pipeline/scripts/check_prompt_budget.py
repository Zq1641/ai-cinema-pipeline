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
    r"(?i)(?:\b(?:no|without|never|avoid|forbid|prohibit|strictly\s+prohibit|do\s+not\s+use|zero)\b[^.;!?\n]*)"
)
BAKED_TRANSITION_RE = re.compile(
    r"(?i)(?:\bfade\s*(?:in|out|to\s*black|from\s*black)\b|\bfade[\s-]*in[\s/-]*out\b|"
    r"\bdip\s*to\s*black\b|\bcross[\s-]*dissolve\b|\bsoft\s*black\s*dissolve\b|"
    r"\bblack\s*(?:screen|frame)?\s*(?:dissolve|fade|transition)\b|"
    r"\bdissolve\s*(?:to|into\s*black|transition|in|out)\b|"
    r"\bwipe\s*transition\b|\bflash\s*transition\b|\bblur\s*transition\b|\btransition\s*effect\b)"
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


def evaluate_budget(text: str, platform: str, lang: str = "en") -> dict:
    clean = text.strip()
    char_count = len(clean)
    word_count = len(clean.split()) if clean else 0
    if lang not in BUDGETS or platform not in BUDGETS[lang]:
        raise ValueError(f"Unsupported platform '{platform}' or language '{lang}'.")
    opt_min, opt_max, hard_cap = BUDGETS[lang][platform]

    brand_leaks = find_higgsfield_leaks(clean)
    if brand_leaks:
        status = "FAIL_BRAND_LEAK"
        advice = (
            f"Forbidden Higgsfield platform identifier(s) detected in deliverable {brand_leaks}. "
            "Remove immediately!"
        )
    elif char_count > hard_cap:
        status = "FAIL_OVER_CAP"
        over_by = char_count - hard_cap
        advice = (
            f"Exceeds hard cap by {over_by} characters! Apply the 4-level lossless compression protocol "
            "(1. Strip empty adjectives -> 2. Offload static appearance to @TAG reference images -> "
            "3. Condense sequential action phrasing -> 4. Preserve all 5 non-negotiables: "
            "@TAGs, first-frame anchor, hand-prop states, FOV, and lighting physics)."
        )
    elif char_count > opt_max:
        status = "WARN_OVER_OPTIMAL"
        over_by = char_count - opt_max
        advice = (
            f"Within hard cap, but {over_by} characters above the optimal sweet spot. "
            "Trim minor modifiers to prevent tail-end attention dilution."
        )
    elif char_count < opt_min:
        status = "WARN_UNDER_OPTIMAL"
        advice = (
            f"Below the recommended optimal floor ({opt_min} chars). "
            "Verify that spatial depth, ocular micro-acting, and lighting physics locks were not dropped."
        )
    else:
        status = "PASS"
        advice = "Character count is within the optimal full-detail sweet spot with zero banned-term leaks."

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
    parser = argparse.ArgumentParser(
        description="Check prompt character budgets (optimal sweet spot & hard cap) and Higgsfield sanitization."
    )
    parser.add_argument("--platform", required=True, choices=sorted(BUDGETS["en"].keys()))
    parser.add_argument("--lang", default="en", choices=["zh", "en"])
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", help="Path to prompt text file")
    group.add_argument("--text", help="Prompt string passed directly")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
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
