# v3.1 架构外科手术改造与实测复盘报告

> 本文档记录从 v2.x 拆分子目录试验到 **v3.1 中英双语全栈单文件满血版 + 总导演前台双层架构 + `@MAP_*`/`@ROUTE_*` 空间与主角动线控制** 的核心动因、实测反例复盘与彻底根治方案。

---

## 一、实测反例复盘（`cd88af74` / `/Users/pony/Desktop/恐怖短片`）

在上一轮端到端实测中，暴露出 5 类致命质量滑坡：

1. **参考目录漏读（32 个 `references/*.md` 跳过 24 个）**：将核心工种拆成薄 `SKILL.md` + 多个 `references/*.md` 后，模型在长上下文压力下未主动读取全部细则，直接凭印象生成，导致专业度退化为业余级。
2. **一杆子捅到底、缺乏阶段确认**：未经过用户分段拍板与资产定妆确认，模型擅自一口气生成整条管线交付物，且遗漏剧本中的关键空镜情绪段落。
3. **Blender 灰暗无光白模（`BLENDER_WORKBENCH`）**：未启用 `BLENDER_EEVEE` / `BLENDER_EEVEE_NEXT` 与高对比彩码材质、点光照明，导致导出的白模参考片灰糊一团，空间与主角走位不可辨识，且生成后无人视觉抽检。
4. **视频提示词缩水**：`05` 的结构从 10+ 模块塌缩成 4 段式约 600 字简写，丢掉前接/后交状态锁与焦段物理约束，引发道具忽有忽无与空间瞬移穿帮。
5. **Editroom MCP 参数幻觉**：提示词脚本出现 `set_audio(pan=0.25)` 与 `export(output_path=...)` 等实际 MCP Schema 中根本不存在的参数。
6. **旧平台名污染交付物**：成表与提示词中仍残留 `Soul 2.0 / Soul Cinema / Higgsfield` 等与实际投喂工作流脱节的名称。

---

## 二、v3.1 根治与演进方案

| 维度 | v2.x 问题做法 | v3.1 彻底解决 |
|---|---|---|
| **Skill 结构** | 薄 `SKILL.md` + 32 个分散 `references/` | **`00`–`09` 全部移除零散外置 `references/`，100% 满血内联单一 `SKILL.md`**；仅前台 `chief-director` 保留 10 卷原始知识库并设强制 `read_file` 审计锁 |
| **交互调度与触发** | 无总导演守门，易抢跑；触发范围偏窄 | **新增 `chief-director` 前台总控**：唯一对客窗口，支持写小说/改剧本/改分镜/做资产/写提示词/配乐/3D预演/铺画布/剪辑等全流程或任意单环节宽泛触发；严格执行 `G0–G8` 分步闸门与 `E001…` 空镜保护 |
| **空间与动线控制** | 仅有文字描述，人物走位与道具交互易失控 | **双轨俯视空间锁**：`Sheet 3` 强制每场景建 `@MAP_<LOC>` 垂直俯视图，并为**每一场戏建 `@ROUTE_<场次_场景>` 主角动线与道具互动路线图**（图生图绑定 `@MAP_*`），下游 `05` 视频提示词与 `09` 画布强制引用连线 |
| **交付形态** | 多份分散 JSON / MD / 7-Sheet 表格 | **严格双文件交付**：`{项目名}_剧本.docx` + `{项目名}_AI制片总表.xlsx`（8-Sheet 35 列全合一总表）；`PROJECT-MEMO.md` 仅应用户明确要求单独创建，绝不入表 |
| **画图/视频平台** | 混杂 Soul 2.0 / Soul Cinema 等 | **交付物与脚本零 Higgsfield 泄漏**：视频首选 **Seedance 2.5**；静帧首选 **Seedream 5.5 / Nano Banana Pro**，特殊创意选 **Midjourney**（仅保留一行底层版权致谢） |
| **Blender 预演** | 模式分叉 + 灰暗 `BLENDER_WORKBENCH` | **按需触发 + 彩码带光 `BLENDER_EEVEE`**：至少 1 张参考图 + 影史参考 → 确认参数 → 渲染后强制 `read_file` 抽检 → 回写精确 V2V 至总表 |
| **Editroom 精剪** | 含虚构 MCP 参数 | **成片后主动询问按需启用**：校验脚本与指引 100% 匹配本地 43 个真实 Editroom MCP 工具 Schema |
| **语种聚焦** | 单套维护易脱节 | **提供完整独立的中英双语全栈（`zh/` & `en/`）**：两套各自含全量 `chief-director` 10 卷知识库、`00`–`09` 单文件满血 Skill 与配套自动化脚本 |

---

## 三、自动化硬校验矩阵升级

所有脚本同步升级为与 v3.1 对齐并直接拦截反例缺陷：

- `00/scripts/check_prompt_budget.py`：内置 `find_higgsfield_leaks()`（直接 `FAIL_BRAND_LEAK`）与 `find_baked_transition_violations()`（拦截 AI 生视频提示词内的黑场、淡入淡出、叠化、软叠入/出画），不限提示词字数上限（仅守细节下限防偷懒），主推 Seedance 2.5（完整 10–12 段式）与 Seedream 5.5 / Nano Banana Pro / Midjourney。
- `00/scripts/validate_master_xlsx.py` & `02/scripts/generate_master_xlsx.py`：生成与校验 **8-Sheet 35 列制片总表**（默认支持 **`4–30s` 弹性分段规划**含 `8–20s` 流畅多镜头组与 `15–30s` 亮点一镜到底并提示 Blender 预演，严查道具继承、Sheet 3 `@MAP_*` 俯视图与 `@ROUTE_*` 分场主角动线图闭环、T2I ≥80 字、纯净无转场视频提示词引用 `@MAP_*` 与 `@ROUTE_*`、Sheet 7 禁真人作曲家、Sheet 8 `F/E` 全覆盖及零 Higgsfield 泄漏）。
- `05/scripts/validate_video_prompt.py`：拦截 4 段式偷工缩水、`Soul/Higgsfield` 泄漏、视场角漂移以及**任何后期转场/淡入淡出/黑场软叠入出画**。
- `06/scripts/validate_score_brief.py`：新增 `Higgsfield` 品牌泄漏检查并继续严守无真人姓名规则。
- `07/scripts/validate_previs_spec.py`：直接判定 `BLENDER_WORKBENCH` 为失败，强制 `BLENDER_EEVEE` / `BLENDER_EEVEE_NEXT` 与彩码照明声明。
- `08/scripts/validate_edit_plan.py`：新增 `--prompt` 文本审计，按真实 43 工具白名单逐参数核验，零容忍 `pan` / `output_path` 等幻觉字段。
- `09/scripts/build_canvas_plan.py` & `validate_canvas_plan.py`：从 8-Sheet 总表 1:1 编译零重叠无限画布执行图（支持 LibTV 桌面端 MCP 等），隔离生图/音频区与生视频区，自动连接 `@MAP_* → @ROUTE_*` 动线图生图链、多状态资产图生图链及视频引用线，并强校验数量 1:1 一致性。
