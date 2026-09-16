# Contributing · 贡献指南

欢迎 PR！本仓是创作者管线，"可控"优先于"更快"，请配合以下流程。

## 怎么用（先跑通再改）

```bash
git clone https://github.com/Zq1641/ai-cinema-pipeline.git
```

零依赖：每个 Skill 就是一个 `.md` 文件，喂给你的 Agent 即用。改之前请先按 README 跑通一条小片（比如 15 秒品牌片流程），确认你理解六棒交接。

## PR 规范

1. 一个 PR 只做一件事；中文或英文描述均可，讲清"改了哪个 Skill、为什么"。
2. 涉及 Skill 行为变更请附：改前/改后输出对比 + 回归思路（有没有破坏 @TAG 协议 / 交接格式）。
3. **不要碰署名分区**：`LIRA` / `ACTING` / `CINEDANCE` 三文件原创属于 Higgsfield AI，大改前请先开 Issue 对齐；LICENSE 的署名分区不要自行改动。
4. 不要提交：`.DS_Store`、编辑器临时文件、私人素材（见 `.gitignore`）。

## 行为准则

对事不对人，不接受人身攻击与广告 PR。晒成片与翻车报告同样欢迎（Issue 见模板）。
