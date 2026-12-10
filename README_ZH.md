# PONY ATELIER · AI Cinema Pipeline v3.2（全中文总览入口）

<p align="center">
  <img src="assets/banner.svg" alt="PONY ATELIER · AI Cinema Pipeline v3.2 — From a One-Line Spark to a Shippable Master Film" width="100%" />
</p>

<p align="center">
  <a href="https://zq1641.github.io/ai-cinema-pipeline/"><img src="https://img.shields.io/badge/🎬_交互式教程官网-GitHub_Pages-E5A93C?style=for-the-badge" alt="交互式教程官网" /></a>
  <a href="examples/rain-courier-45s/README.md"><img src="https://img.shields.io/badge/📦_45秒实测样例-.docx_%2B_.xlsx-3DD68C?style=for-the-badge" alt="45秒实测样例" /></a>
  <a href="README.md"><img src="https://img.shields.io/badge/🇺🇸_English_Homepage-README.md-blue?style=for-the-badge" alt="English Homepage" /></a>
  <a href="zh/README.md"><img src="https://img.shields.io/badge/🇨🇳_中文工作区-zh%2FREADME.md-red?style=for-the-badge" alt="中文工作区" /></a>
  <a href="en/README.md"><img src="https://img.shields.io/badge/🇺🇸_English_Workspace-en%2FREADME.md-green?style=for-the-badge" alt="English Workspace" /></a>
</p>

> **这不是又一套 AI 提示词模板，而是一条拥有“前厅总导演 + 10 门满血执行工种 + 17 道 Python 确定性脚本”的工程化 AI 电影制片流水线（支持 AIGC 全流程及写小说/改剧本/改分镜/做资产/写提示词/配乐/3D预演/无限画布/自动剪辑任意单环节宽泛触发）。**
>
> 从一句话灵感或任意单环节需求出发，到好莱坞工业格式 **`{项目名}_剧本.docx`**、8-Sheet 全合一 **`{项目名}_AI制片总表.xlsx`**（含 **v3.2 全新 16:9 六宫格 / 9:16 四宫格人物资产卡**、强制 **`@MAP_*` 垂直俯视图 + `@ROUTE_*` 分场主角动线图** 与多状态资产血缘）、按需 **`BLENDER_EEVEE` 彩码白模预演**、按需 **`09` 无限画布 1:1 自动建点连线**，再到成片后按需 **Editroom 43 工具自动精剪与 `-14/-16/-23 LUFS` 导出**——提供完全对等的 **全中文（[`zh/`](zh/README.md)）** 与 **全英文（[`en/`](en/README.md)）** 双语生产全栈。

---

## ⚡ 30 秒一行命令安装（支持 Claude Code / Antigravity / Cursor / Codex）

```bash
# 一键安装中文全栈到全部主流 Agent（自动装 python-docx / openpyxl / pillow 校验依赖）
curl -fsSL https://raw.githubusercontent.com/Zq1641/ai-cinema-pipeline/main/install.sh | bash -s -- --lang zh --target all --with-deps

# 若仅安装到 Claude Code 或 Cursor：将 --target 改为 claude 或 cursor 即可
```

安装后打开你的 AI 编程工具，直接发这句开拍：
> *“呼叫 `chief-director`：我想拍一条 45 秒的赛博雨夜短片，讲快递员在暴雨地铁站守护一枚发光琥珀药剂。请先对齐 G0 并出剧本。”*

---

## 🎬 真实成片演示与全套交付样例

### 1. 实拍成片混剪（4 部用本管线从 0 到 1 导演的完整短片）

<p align="center">
  <img src="assets/showcase/showreel-preview.gif" alt="4部AI悬疑惊悚短片实拍成片混剪" width="100%" />
</p>

### 2. 真实 `BLENDER_EEVEE` 3D 预演 ⟶ 实拍 V2V 逐帧对照（《夜归 / 反插的筷子与空碗》S12 & S13）

<p align="center">
  <img src="assets/showcase/blender-previs-vs-live.gif" alt="Blender EEVEE 3D预演与实拍V2V同屏对照" width="100%" />
</p>

### 3. 下载真实项目剧本与 8-Sheet 总表（[`examples/folk-horror-anthology/`](examples/folk-horror-anthology/README.md)）

<table>
<tr>
  <td align="center" width="25%">
    <img src="assets/showcase/poster-portrait.jpg" width="100%" alt="全家福的眨眼" /><br/>
    <b>《全家福的眨眼》</b> (90s)<br/>
    <a href="examples/folk-horror-anthology/The_Blinking_Portrait/全家福的眨眼_剧本.docx">剧本 .docx</a> ·
    <a href="examples/folk-horror-anthology/The_Blinking_Portrait/全家福的眨眼_AI制片总表.xlsx">总表 .xlsx</a>
  </td>
  <td align="center" width="25%">
    <img src="assets/showcase/poster-chopsticks.jpg" width="100%" alt="夜归 / 反插的筷子与空碗" /><br/>
    <b>《反插的筷子与空碗》</b> (60s)<br/>
    <a href="examples/folk-horror-anthology/Midnight_Chopsticks/反插的筷子与空碗_剧本.docx">剧本 .docx</a> ·
    <a href="examples/folk-horror-anthology/Midnight_Chopsticks/反插的筷子与空碗_AI制片总表.xlsx">总表 .xlsx</a>
  </td>
  <td align="center" width="25%">
    <img src="assets/showcase/poster-elevator.jpg" width="100%" alt="电梯里的背身客" /><br/>
    <b>《电梯里的背身客》</b> (60s)<br/>
    <a href="examples/folk-horror-anthology/Elevator_Passenger/电梯里的背身客_剧本.docx">剧本 .docx</a> ·
    <a href="examples/folk-horror-anthology/Elevator_Passenger/电梯里的背身客_AI制片总表.xlsx">总表 .xlsx</a>
  </td>
  <td align="center" width="25%">
    <img src="assets/showcase/poster-peephole.jpg" width="100%" alt="门缝里的视线" /><br/>
    <b>《门缝里的视线》</b> (75s)<br/>
    <a href="examples/folk-horror-anthology/Red_Light_Peephole/门缝里的视线_剧本.docx">剧本 .docx</a> ·
    <a href="examples/folk-horror-anthology/Red_Light_Peephole/门缝里的视线_AI制片总表.xlsx">总表 .xlsx</a>
  </td>
</tr>
</table>

> 另附第 5 套无限画布编排 JSON 实例（[`Midnight_Washbasin`](examples/folk-horror-anthology/Midnight_Washbasin/)），以及 **v3.2 45 秒 0 报错实战样例**（[`examples/rain-courier-45s/`](examples/rain-courier-45s/README.md)）：

| 交付物 | 生成脚本 | 实测链接与校验状态 |
|---|---|---|
| **好莱坞标准剧本** | `01-screenplay/scripts/export_screenplay_docx.py` | [`The_Last_Vial_Screenplay.docx`](examples/rain-courier-45s/The_Last_Vial_Screenplay.docx)（源自 [`script.md`](examples/rain-courier-45s/script.md)） |
| **8-Sheet 35列总表** | `02-pony-cinecut-plan/scripts/generate_master_xlsx.py` | [`The_Last_Vial_AI_Production_Master.xlsx`](examples/rain-courier-45s/The_Last_Vial_AI_Production_Master.xlsx)（含 `16:9 六宫格` 人物卡、`@MAP_*`/`@ROUTE_*`、`BLENDER_EEVEE` 与纯净 Seedance 2.5 词） |
| **G4 确定性全表校验** | `00-cinema-pipeline/scripts/validate_master_xlsx.py` | `[PASS] Stage=g4 \| Segments=5 \| Total=45.0s \| Errors=0`（[一键复现教程](examples/rain-courier-45s/README.md)） |

---

## 普通 AI 提示词 vs. AI Cinema Pipeline v3.2

| 对比维度 | 普通 AI 视频提示词 | PONY ATELIER · AI Cinema Pipeline v3.2 |
|---|---|---|
| **人物与道具连贯** | 进屋道具消失，换镜就崩脸 | Python 硬锁 `Incoming/Outgoing` 道具交接 + `16:9六宫格 / 9:16四宫格` 纯中灰棚拍资产卡 |
| **空间与机位调度** | 角色乱走穿模，机位越轴没法剪 | Sheet 3 强制 `@MAP_*` 垂直俯视图 + `@ROUTE_*` 分场主角动线图并强绑定视频词 |
| **剪辑与后期可用性** | AI 原片自带黑场淡出，剪辑师没法接 | **纯净原生视频铁律**（硬拦截叠化/黑场并放行否定护栏）+ `E001` 空镜保护 |
| **3D 预演与自动剪辑** | 复杂一镜到底全靠抽卡碰运气 | 按需彩码带光 `BLENDER_EEVEE` 预演 + 1:1 无限画布（`09`）+ 43 工具 Editroom 自动剪辑（`08`） |

---

## 一、它彻底解决了 AIGC 影视创作中的哪些痛点？

<p align="center">
  <img src="assets/aigc-problems.svg" alt="6大 AIGC 痛点与 v3.1 工程化根治方案" width="100%" />
</p>

1. **跨镜道具瞬移与角色动线失控（“进客厅红苹果没了 / 角色乱走”）**：`Sheet 1` 第 14–15 列死锁 **`承接状态(Incoming)`** 与 **`交出状态(Outgoing)`**，由 Python 脚本硬拦截 `DROPPED_PROP`；`Sheet 3` 强制建档 **`@MAP_*` 垂直俯视图**与每场戏专属 **`@ROUTE_*` 主角动线与道具互动路线图**，下游 `05` 视频提示词强制引用。
2. **大模型跳读参考目录导致交付降级**：v3.1 将 `00`–`09` 全部执行 Skill 保持为 **单文件满血结构（零外置 `references/` 子目录）**；仅前台 `chief-director` 独享 10 卷本地好莱坞知识库并设强制 `read_file` 引据锁（复盘见 [ARCHITECTURE-UPGRADE-v3.md](ARCHITECTURE-UPGRADE-v3.md)）。
3. **Agent 一口气抢跑、乱删气氛与空镜**：严控 **`G0–G8` 强制阶段门禁**，用户未拍板绝不偷跑下游；`Sheet 8` 独立编号 `E001…` 保护原剧本中的环境氛围与呼吸空镜。
4. **机械碎切（2 秒一段）& 复杂长镜漂移**：全面升级为 **`4–30s` 弹性分段规划**——支持 `8–20s` 流畅多镜头组提效，也支持 **`20–30s` FPV 穿越机 / 场景转化斯坦尼康一镜到底**，并与按需 Blender EEVEE 预演锁死空间轨线。
5. **AI 擅自烘焙淡入淡出与黑场毁掉原片**：确立 **纯净原生视频素材铁律**，脚本硬拦截视频词内的淡入淡出、叠化、黑场软叠入/出画（同时放行“严禁淡入淡出”否定护栏，零误报），把所有转场特效审美留给人类剪辑师。
6. **提示词偷工缩水、交付物碎片化 & 配乐真名被拒审**：彻底取消所有提示词字数上限（仅守细节下限防偷懒）；严格交付 **1 剧本 `.docx` + 1 总表 `.xlsx`** 双文件（`PROJECT-MEMO.md` 仅按需单开绝不塞表）；Sheet 7 强制纯器乐标记并拦截 20+ 位真实作曲家姓名。

---

## 二、v3.2 核心架构与亮点一览

<p align="center">
  <img src="assets/pipeline.svg" alt="v3.1 总导演前台 + 10门单文件工种架构" width="100%" />
</p>

- **前台 `chief-director` 统领全局（宽泛触发 × 10 卷好莱坞百科 × 译制片幽默陪跑）**：唯一用户沟通入口，无论全流程制作还是单独写小说/改剧本/改分镜/做资产/写提示词/配乐/预演/铺画布/剪辑均可触发；聊天自带鲜活真实的片场老江湖口癖与毒舌吐槽，但通过**人格隔离防火墙**绝不污染正式剧本、表格与提示词正文。
- **按需 `BLENDER_EEVEE` 彩码有光影预演（告别糊成一团的灰白模）**：针对 `15–30s` 亮点长镜按需触发；渲染后由总导演强制抽帧 `read_file` 视觉复核，确认无穿模、轮廓分明再锁入 Seedance 2.5 四件套 V2V 提示词（见下图）：

<p align="center">
  <img src="assets/blender-v2v.svg" alt="按需 Blender EEVEE 到 Seedance 2.5 V2V 闭环" width="100%" />
</p>

- **极简 2 文件交付 · 8-Sheet 总表 · 按需 `09` 无限画布自动编排**：一表统管分镜、防穿帮状态、**双版式人物资产卡**、`@MAP_*` 俯视图、`@ROUTE_*` 分场主角动线图、多状态场景/道具提示词、表演总档与音色锁、直通 Seedance 2.5 视频词、后期剪辑缝、纯器乐配乐以及空镜覆盖审计；通过 Gate 4 后可一键同步铺进 LibTV 桌面端 MCP 等无限画布工作台。
- **v3.2 全新人物资产卡新范式（彻底废除旧版三视图）**：
  - **死锁视觉规范**：背景完全固定死**纯色无缝中性中灰影棚背景**，灯光采用**专业摄影棚人像摄影灯光（柔和细腻面光 + 清晰凌厉人物轮廓光）**；
  - **Gate 3 双版式二选一**：进入人物资产规划时主动询问用户选择 **`16:9 横版六宫格`**（3×2，展现外貌角度更多更完整）或 **`9:16 竖版四宫格`**（2×2：左上正面头部、右上侧面头部、左下正面无头身体、右下背面无头身体，人物占比面积更大、细节更清晰）；
  - **全链路脚本校验闭环**：`03-lira-image` 内置白模参考与 4 个脚本（`prepare_card_request.py` / `check_card_request.py` / `compose_character_card.py` / `verify_native_pixels.py` 原像素无损拼合校验），`Sheet 2` 扩展至 13 列，`09-canvas-orchestrator` 支持整卡 `card` 与分格展开 `atomic` 双模式。

<p align="center">
  <img src="assets/master-workbook.svg" alt="双文件极简交付与 8-Sheet 35列总表结构" width="100%" />
</p>

---

## 三、30 秒上手使用指南

```bash
git clone https://github.com/Zq1641/ai-cinema-pipeline.git
cd ai-cinema-pipeline
pip install python-docx openpyxl pillow
```

1. **挂载使用**：将 [`zh/skills/*`](zh/skills)（全中文制片）或 [`en/skills/*`](en/skills)（全英文制片）复制/挂载到你的 Agent（Antigravity / Claude Code / Cursor / Codex）技能目录中。
2. **对话式开拍**：直接呼叫 **`chief-director`**——*“呼叫总导演，我想从一句话灵感开始拍一条 45 秒的雨夜悬疑短片，帮我推进 G0–G1。”*
3. **逐关共审推进**：
   <p align="center"><img src="assets/workflow.svg" alt="G0-G8 阶段门禁与 13 个自动化校验脚本" width="100%" /></p>
4. **2026 主流模型路由**：视频主力 **Seedance 2.5**（兼容 MAGI-2 / Kling 4.0 / MiniMax H3 / Veo 3.1 / Sora 2 / Runway 4.5）；写实精修静帧 **即梦 Seedream 5.5 / Nano Banana Pro**；风格化概念静帧 **Midjourney**；配乐 **Suno / Udio**。

---

## 四、深入各版本工作区与原创致谢

- 🇨🇳 **中文全栈完整说明书与脚本清单**：[zh/README.md](zh/README.md) ｜ [zh/SYSTEM-INTRO.md](zh/SYSTEM-INTRO.md)
- 🇺🇸 **English Full Edition**：[README.md](README.md) ｜ [en/README.md](en/README.md) ｜ [en/SYSTEM-INTRO.md](en/SYSTEM-INTRO.md)
- 🛠️ **v3.2 架构演进与实测复盘**：[ARCHITECTURE-UPGRADE-v3.md](ARCHITECTURE-UPGRADE-v3.md)

> **原创归属与开源协议（MIT）**：`03-lira-image`、`04-acting-system`、`05-cinedance-director` 核心方法论致敬 [Higgsfield AI](https://higgsfield.ai) 原创体系，v3.2 人物资产卡原子分格校验与原像素无损拼合方法论借鉴开源项目 [`character-asset-card`](https://github.com/GaryLauLGY/character-asset-card)，并由 Pony 完成去绑架化深度重构；`chief-director`、10 卷百科、`00` 校验体系、`01-screenplay`、`02-pony-cinecut-plan`、`06-cine-score-composer`、`07-cinematographer-blender`、`08-editor-editroom`、`09-canvas-orchestrator` 及全套 17 个 Python 脚本由 **Pony (PONY ATELIER)** 原创构建（详见 [LICENSE](LICENSE) 与 [NOTICE.md](NOTICE.md)）。欢迎访问 [交互式教程官网](https://zq1641.github.io/ai-cinema-pipeline/) 或在 [Discussions](https://github.com/Zq1641/ai-cinema-pipeline/discussions) 晒出你的作品；如果本管线帮到了你的创作，欢迎点一颗 **⭐ Star**！
