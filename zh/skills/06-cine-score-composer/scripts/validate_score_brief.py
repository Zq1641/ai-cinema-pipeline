#!/usr/bin/env python3
"""Validate film score briefs and Suno/Udio prompts for detail floor (unlimited length), instrumental lock, composer-name & Higgsfield safety."""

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

BANNED_COMPOSERS = [
    "Hans Zimmer", "John Williams", "Howard Shore", "Danny Elfman",
    "Hildur Gudnadottir", "Hildur Guðnadóttir", "Ludwig Goransson", "Ludwig Göransson",
    "Daniel Pemberton", "Nicholas Britell", "Colin Stetson", "Jonny Greenwood",
    "Jon Brion", "Gustavo Santaolalla", "Mac Quayle", "Ennio Morricone",
    "Joe Hisaishi", "Ryuichi Sakamoto", "Max Richter", "Jóhann Jóhannsson",
    "Trent Reznor", "Atticus Ross", "Thomas Newman", "Alexandre Desplat",
    "汉斯·季默", "汉斯季默", "约翰·威廉姆斯", "霍华德·肖", "丹尼·艾夫曼",
    "希尔杜·古德纳多蒂尔", "路德维希·戈兰松", "久石让", "坂本龙一", "莫里康内",
]


def _scan_banned_names(text: str) -> list[str]:
    return [name for name in BANNED_COMPOSERS if re.search(re.escape(name), text, re.I)]


def validate_json_brief(data: dict, platform: str, lang: str) -> dict:
    errors: list[str] = []
    warnings: list[str] = []

    leaks = budget_mod.find_higgsfield_leaks(json.dumps(data, ensure_ascii=False))
    if leaks:
        errors.append(f"检测到禁用平台标识 {leaks}，请清除！")

    if not data.get("anti_references"):
        errors.append("缺少反参考黑名单 (anti_references)。")
    if not data.get("silence_spots"):
        errors.append("缺少静音点设计 (silence_spots)，有听觉疲劳风险。")
    for ch in data.get("characters", []):
        if not ch.get("motif"):
            errors.append(f"角色 '{ch.get('name', '?')}' 缺少主导动机 (motif)。")

    prompts = data.get("prompts", [])
    if not prompts:
        errors.append("缺少可生成的音乐提示词列表 (prompts)。")

    for p in prompts:
        pid = p.get("id", "unknown")
        ptext = str(p.get("text", "")).strip()
        if not ptext:
            errors.append(f"[{pid}] 提示词内容为空。")
            continue
        if not re.search(r"\binstrumental\b|纯器乐|无词纯音乐|无人声", ptext, re.I):
            errors.append(f"[{pid}] 缺少强制纯器乐标记（instrumental / 纯器乐）。")
        hits = _scan_banned_names(ptext)
        if hits:
            errors.append(f"[{pid}] 提示词内含真实作曲家姓名 {hits}，请用声学特征替代以防版权拦截！")
        bres = budget_mod.evaluate_budget(ptext, platform, lang)
        if bres["status"] == "FAIL_BRAND_LEAK":
            errors.append(f"[{pid}] {bres['advice']}")
        elif bres["status"] != "PASS":
            warnings.append(f"[{pid}] {bres['advice']}")

    if not data.get("stems_and_mixing"):
        warnings.append("建议补充 Stems 分轨与 DAW 混音建议。")

    return {"passed": len(errors) == 0, "prompt_count": len(prompts), "errors": errors, "warnings": warnings}


def validate_md_brief(md_text: str, platform: str, lang: str) -> dict:
    errors: list[str] = []
    warnings: list[str] = []

    leaks = budget_mod.find_higgsfield_leaks(md_text)
    if leaks:
        errors.append(f"检测到禁用平台标识 {leaks}，请清除！")

    if not re.search(r"(反参考|Anti-Reference)", md_text, re.I):
        errors.append("Brief 缺少反参考章节。")
    if not re.search(r"(静音点|Silence Spot)", md_text, re.I):
        errors.append("Brief 缺少静音点规划。")

    code_blocks = re.findall(r"```(?:text|prompt)?\n(.*?)```", md_text, re.S)
    if not code_blocks:
        errors.append("未找到任何 ``` 代码块包裹的音乐提示词。")

    for idx, block in enumerate(code_blocks, start=1):
        b = block.strip()
        if not b or "{{" in b:
            continue
        if not re.search(r"\binstrumental\b|纯器乐|无词纯音乐|无人声", b, re.I):
            errors.append(f"[Prompt #{idx}] 缺少纯器乐标记（instrumental / 纯器乐）。")
        hits = _scan_banned_names(b)
        if hits:
            errors.append(f"[Prompt #{idx}] 检测到禁用的真实作曲家姓名 {hits}！")
        bres = budget_mod.evaluate_budget(b, platform, lang)
        if bres["status"] == "FAIL_BRAND_LEAK":
            errors.append(f"[Prompt #{idx}] {bres['advice']}")
        elif bres["status"] != "PASS":
            warnings.append(f"[Prompt #{idx}] {bres['advice']}")

    return {"passed": len(errors) == 0, "prompt_count": len(code_blocks), "errors": errors, "warnings": warnings}


def main() -> int:
    parser = argparse.ArgumentParser(description="校验影视配乐 Brief 及 Suno/Udio 提示词版权安全与细节完整度（不限字数）。")
    parser.add_argument("brief", help="Score Brief 的 .json 或 .md 文件路径")
    parser.add_argument("--platform", default="suno", choices=["suno", "suno_compact", "udio"])
    parser.add_argument("--lang", default="zh", choices=["zh", "en"])
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    p = Path(args.brief)
    raw = p.read_text(encoding="utf-8")
    res = validate_json_brief(json.loads(raw), args.platform, args.lang) if p.suffix.lower() == ".json" else validate_md_brief(raw, args.platform, args.lang)

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"[{'PASS' if res['passed'] else 'FAIL'}] prompts={res.get('prompt_count', 0)} | errors={len(res['errors'])}")
        for e in res["errors"]:
            print("  ERROR:", e)
        for w in res["warnings"]:
            print("  WARN:", w)
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
