# PONY ATELIER · AI Cinema Pipeline（v3.2 中文总表制片体系）

> 一个中心前台（`chief-director`）统领 10 门单一满血执行 Skill（`00`–`09`），以 **`1 份专业剧本 .docx + 1 份 8-Sheet 全合一总表 .xlsx`** 交付全流程 AI 影视制作，并支持按需一键铺进无限画布工作台（LibTV 桌面端等）。

---

## 端到端协作流程图

```mermaid
flowchart TD
    U(["导演 / 用户创意输入"]) --> CD["chief-director 总导演前台<br/>必读 10 卷本地 KB · 毒舌伴聊 · G0-G8 闸门"]
    CD -->|"G1: 剧作锁定"| S01["01-screenplay<br/>Word 标准剧本 .docx"]
    CD -->|"G2: 4-30s弹性分段 & 空镜 E001 保护"| S02["02-pony-cinecut-plan<br/>8-Sheet总表（8-20s镜头组 / 20-30s一镜到底）"]
    CD -->|"G3: 人物卡(16:9六宫格/9:16四宫格)/俯视图/动线图与表演"| S03["03-lira-image & 04-acting-system<br/>Seedream 5.5 / NBP / Midjourney 资产提示词<br/>Sheet 2-5(人物资产卡 & @MAP_* & @ROUTE_*) + 表演 & 音色锁"]
    CD -->|"15-30s FPV/斯坦尼康亮点长镜触发"| S07["07-cinematographer-blender<br/>彩码带光 EEVEE 白模渲染 .mp4"]
    S07 -->|"总导演 read_file 逐帧视觉验收"| CD
    CD -->|"G4: 纯净无转场视频词与配乐入表"| S05["05-cinedance-director & 06-cine-score-composer<br/>Sheet 1 纯净Seedance 2.5提示词(引@MAP_*/@ROUTE_*) + Sheet 7"]
    S05 -->|"用户确认后按需接入无限画布"| S09["09-canvas-orchestrator<br/>LibTV桌面端/MCP/CLI 1:1 零重叠建点+填词+图生图/动线连线"]
    S09 -->|"用户生成全部音视频素材后"| ASK{"需要 Editroom 自动精剪吗?"}
    ASK -->|"不需要"| DONE(["双文件圆满收工"])
    ASK -->|"需要"| S08["08-editor-editroom<br/>43工具校验 + macOS 引导 / MCP 精剪导出"]
```

---

## 交付物铁律（极简零冗余）

默认项目目录只交付 **2 个文件**：
1. **`{项目名}_剧本.docx`**：通过 [export_screenplay_docx.py](skills/01-screenplay/scripts/export_screenplay_docx.py) 导出的标准中文字体剧本。
2. **`{项目名}_AI制片总表.xlsx`**：通过 [generate_master_xlsx.py](skills/02-pony-cinecut-plan/scripts/generate_master_xlsx.py) 生成的 **8-Sheet 35 列全合一总表**：
   - `Sheet 1 - 分镜与视频全案`：35 列，含时间码、前后承接 `Incoming/Outgoing` 状态、`F/E` 镜号分类、表演指导、直通 Seedance 2.5 视频提示词与按需 Blender 预演控制词
   - `Sheet 2 - 角色资产库`：13 列，含全新人物资产卡版式（`16:9六宫格` / `9:16四宫格`）、固定纯灰背景与棚拍柔和面光+凌厉轮廓光 T2I 提示词与锁定音色
   - `Sheet 3 - 场景资产库`：含垂直俯视图（`@MAP_*`）、分场主角动线图（`@ROUTE_*`）及通用场景多视角/光线基准 T2I 提示词
   - `Sheet 4 - 核心道具资产库`：含通用道具材质/损耗 T2I 提示词
   - `Sheet 5 - 品牌视觉与符号`：Logo/字体/包装规范与 T2I 提示词
   - `Sheet 6 - 镜头衔接缝与连贯审计`：跨镜缝隙动作/声音/视听连续性核验
   - `Sheet 7 - 配乐设计方案与AI音频提示词`：静音点、声部规则与无真人姓名安全 Suno/Udio 提示词
   - `Sheet 8 - 剧本覆盖率与遗漏审计`：逐项核查全部正戏场次 `F` 与空镜氛围 `E` 100% 落表
3. **可选备忘录**：仅当用户明确提出需要时，才生成独立的 `PROJECT-MEMO.md`；绝不将该备忘录写进 `.xlsx`。

---

## Skill 全景一览（全单文件满血架构）

| 模块 | 目录与核心文件 | 核心职责 | 配套确定性脚本 |
|---|---|---|---|
| **总导演前台** | [chief-director](skills/chief-director/SKILL.md) | 唯一用户对话窗口、G0–G8 闸门把关、10 卷 KB（`references/`）强制检索、Blender 帧审、踩坑雷达 | 对应 10 卷 KB 检索机制 |
| **00 总控校验** | [00-cinema-pipeline](skills/00-cinema-pipeline/SKILL.md) | 阶段状态校验、细节完整度（不限字数）、去品牌泄漏扫描、全表与连续性校验 | [check_prompt_budget.py](skills/00-cinema-pipeline/scripts/check_prompt_budget.py) / [validate_master_xlsx.py](skills/00-cinema-pipeline/scripts/validate_master_xlsx.py) / [validate_continuity.py](skills/00-cinema-pipeline/scripts/validate_continuity.py) |
| **01 工业编剧** | [01-screenplay](skills/01-screenplay/SKILL.md) | 7 导师叙事系统、6 层防漏洞自检与专业 Word 导出 | [export_screenplay_docx.py](skills/01-screenplay/scripts/export_screenplay_docx.py) |
| **02 分镜制表** | [02-pony-cinecut-plan](skills/02-pony-cinecut-plan/SKILL.md) | D1–D16/E1–E18 公式、空镜 `E001`、8-Sheet 35 列总表生成与校验 | [generate_master_xlsx.py](skills/02-pony-cinecut-plan/scripts/generate_master_xlsx.py) / [generate_cinecut_xlsx.py](skills/02-pony-cinecut-plan/scripts/generate_cinecut_xlsx.py) / [validate_cinecut_xlsx.py](skills/02-pony-cinecut-plan/scripts/validate_cinecut_xlsx.py) |
| **03 美术出图** | [03-lira-image](skills/03-lira-image/SKILL.md) | 人物资产卡新范式（16:9 六宫格 / 9:16 四宫格 · 纯灰背景+柔面光+凌厉轮廓光）、`@MAP_*` 俯视图与 `@ROUTE_*` 主角动线图（Seedream 5.5 / NBP / Midjourney） | [prepare_card_request.py](skills/03-lira-image/scripts/prepare_card_request.py) / [check_card_request.py](skills/03-lira-image/scripts/check_card_request.py) / [compose_character_card.py](skills/03-lira-image/scripts/compose_character_card.py) / [verify_native_pixels.py](skills/03-lira-image/scripts/verify_native_pixels.py) |
| **04 表演导演** | [04-acting-system](skills/04-acting-system/SKILL.md) | 压力下的可观测微动作体系、不限字数锁定音色与台词情绪曲线 | 总表 Sheet 1 & Sheet 2 联动 |
| **05 视频装配** | [05-cinedance-director](skills/05-cinedance-director/SKILL.md) | 4-D 与满血 10–12 段提示词装配（主推 Seedance 2.5，不限字数，绑定 `@MAP_*`、`@ROUTE_*` 与 Blender V2V） | [validate_video_prompt.py](skills/05-cinedance-director/scripts/validate_video_prompt.py) |
| **06 影视配乐** | [06-cine-score-composer](skills/06-cine-score-composer/SKILL.md) | 3 轮 11 问 Spotting、11 组安全情绪替换矩阵、无版权违禁纯器乐提示词 | [validate_score_brief.py](skills/06-cine-score-composer/scripts/validate_score_brief.py) |
| **07 摄影预演** | [07-cinematographer-blender](skills/07-cinematographer-blender/SKILL.md) | 按需高潮段构图调度与 **彩码带光 `BLENDER_EEVEE`** 白模运镜控制（需参考图+逐帧验收） | [validate_previs_spec.py](skills/07-cinematographer-blender/scripts/validate_previs_spec.py) |
| **08 后期精剪** | [08-editor-editroom](skills/08-editor-editroom/SKILL.md) | 成片后按需触发：默奇剪辑节奏、macOS 挂载指北与真实 43 工具 Editroom MCP 执行 | [validate_edit_plan.py](skills/08-editor-editroom/scripts/validate_edit_plan.py) |
| **09 画布编排** | [09-canvas-orchestrator](skills/09-canvas-orchestrator/SKILL.md) | 按需自动接入 LibTV 桌面端 MCP / 无限画布：1:1 零重叠分区建点、填词（含 16:9/9:16 人物卡与原子模式）与 `@MAP_*`/`@ROUTE_*`/多状态自动连线 | [build_canvas_plan.py](skills/09-canvas-orchestrator/scripts/build_canvas_plan.py) / [validate_canvas_plan.py](skills/09-canvas-orchestrator/scripts/validate_canvas_plan.py) |

---

## 原创版权说明

本体系中的图像生成、角色表演及视频摄影调度语言借鉴并致敬 **Higgsfield AI** 原创方法论内核，由 PONY ATELIER 完成全中文工业重构与当前平台适配。面向创作者的全部交付表格与提示词文本已彻底清理无关旧平台命名。
