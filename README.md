# PONY ATELIER · AI Cinema Pipeline

<p align="center">
  <img src="assets/banner.svg" alt="PONY ATELIER · AI Cinema Pipeline — 从一句话灵感，到可交付的成片 + 配乐" width="100%" />
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT" /></a>
  <img src="https://img.shields.io/badge/skills-6-blue" alt="6 skills" />
  <img src="https://img.shields.io/badge/pipeline-screenplay→score-orange" alt="pipeline" />
  <img src="https://img.shields.io/badge/bilingual-中文%20%7C%20EN-red" alt="bilingual" />
  <a href="https://github.com/Zq1641/ai-cinema-pipeline/stargazers"><img src="https://img.shields.io/github/stars/Zq1641/ai-cinema-pipeline?style=social" alt="stars" /></a>
</p>

> **这不是又一个 AI 视频 Skill。这是一条可交付的 AI 电影生产线。**
> 从"一句话灵感"到"可剪辑的成片 + 可生成的配乐"：**编剧 screenplay → 剪辑 PONY cinecut-plan → 美术 LIRA → 表演 ACTING → 导演 CINEDANCE → 作曲 cine-score-composer**，六个 Skill 接力，每棒都有明确输入输出、硬门禁和交接协议。
>
> **Not another AI video skill. A shippable AI film pipeline.** Six crafts, one crew, zero "looks okay enough".

- 🇨🇳 中文说明在前，🇺🇸 English version below（condensed mirror）。
- 📌 **署名**：`LIRA` / `ACTING` / `CINEDANCE` 三个 Skill 原创属于 [Higgsfield AI](https://higgsfield.ai)（经许可集成扩展）；`screenplay` / `PONY cinecut-plan` / `cine-score-composer` 与整套管线架构为 Pony（PONY ATELIER）原创。详见文末 Attribution。
- 🙏 如果它让你的 AI 成片前进了一步，请点右上角 **⭐ Star** —— 这是开源作者唯一的 KPI。

---

## 🇨🇳 中文

### 30 秒上手：复制 .md，開機即剧组

```bash
git clone https://github.com/Zq1641/ai-cinema-pipeline.git
cd ai-cinema-pipeline
```

**零安装、零依赖、零构建。** 每个 Skill 就是一个 `.md` 文件——把它喂给你的 Agent（Claude / Cursor / 任何支持 skill 的 Agent），说出你的需求：

```
你：一句灵感——“拍一条 15 秒电商大促品牌片，强调一站式购齐”
Agent（+ screenplay_skill_v2.md）：先定类型/时长/画幅……然后 20+ 个问题深挖……
  → 好莱坞格式 Word 剧本（.docx）
Agent（+ PONY cinecut-plan SKILL v1.1 814.md）：严读 → 严写 → 严查……
  → 唯一交付：1 个 XLSX 作战地图（7 表，剪辑照此拼接）
三路并行（+ LIRA / ACTING / cine-score-composer）：美术、表演、配乐同时开工……
  → 参考图+Soul ID / 表演文本 / Suno 配乐包
Agent（+ CINEDANCE HIGGSFIELD SKILL.md）：最后总装……
  → 逐镜英文视频 prompt（Seedance 2.5 / Kling / H3 直接投喂）
```

> ⭐ **跑通第一镜了？点个 Star 吧** —— 让更多做 AI 影视的人发现它：https://github.com/Zq1641/ai-cinema-pipeline

### 它解决什么：每一次 AI 生成都死在"看着还行"吗？

打开 AI 视频工具，喂一段提示词，等 30 秒。你得到的是一段**能看、不能用**的素材——

> 人物突然换脸；产品灯光穿模；运镜飞一半冻住；剪辑找不到匹配剪辑点；配乐和画面毫无关系。

市面上绝大多数"AI 影视 Skill"本质是 **prompt 模板 + 说明书**：能生图，保不住人物一致；能生视频，组不成成片；能生音乐，对不上画面；能写剧本，AI 拍不了。它们是工具，不是管线。

<p align="center"><img src="assets/pipeline.svg" alt="六工种接力管线" width="100%" /></p>

### 六个 Skill，每个都能独立开工，合起来是一条院线

#### ① screenplay —— 编剧（创意的源头，Pony 原创）

| | |
|---|---|
| **定位** | 好莱坞级剧本顾问：从一句话灵感 / 大纲 / 原著，交付可拍摄的 Word 格式剧本 |
| **输入** | 任何创意输入：一句话 / 人设 / 小说片段 / 原有剧本 / 改编源 |
| **输出** | **终稿 = Word（.docx）**，标准格式剧本 + 附录（核心设定备忘录 / 节拍表 / 自查报告） |
| **不管什么** | 不分镜、不写美术 prompt、不写视频 prompt、不配乐（全部交棒） |

<p align="center"><img src="assets/screenplay.svg" alt="五导师五阶段六层自查" width="100%" /></p>

**核心方法——五导师体系**：McKee（故事价值与人物弧光）/ Snyder（救猫咪 15 节拍）/ Campbell（英雄之旅）/ Field（三幕）/ Truby（22 步道德论证）。**五阶段一条龙**：S0 输入识别（五种模式：从零共创/结构补完/改稿/改编/微创作）→ S1 深访 20+ 问（世界硬边界/人物内核/核心冲突/风格受众/禁忌/**交付设置**）→ S2 结构建模 → S3 逻辑压力测试 → S4 二创打磨 → S5 六层自查（逻辑/人物/世界/观影/工艺/情感终点，全过才交付）。

**用法**：把 `screenplay_skill_v2.md` 喂给 Agent → 给一句话 → 按 S0→S5 被追问（含 Word 路径、封面、字体确认）→ 收 `.docx`。工具箱：10 宏观结构 / 15 节拍 / 10 类型片 / 场景铁律（每场必有转折、晚进早出）/ 对白潜文本。故事涉专业领域知识必须联网检索，禁止凭空编造。

**优势**：市面 80% 项目死在"没剧本"——它从源头开工，而不是假设剧本已存在；且终稿是排版精美的工业级剧本，不是 Markdown 草稿。

##### 📌 实战案例：《遗忘者》THE FORGOTTEN —— 一个上午，一句话到 16 集美剧剧本

<p align="center"><img src="assets/case-forgotten.svg" alt="《遗忘者》实战案例" width="100%" /></p>

这是作者用 screenplay skill 做的一次**真实全流程测试**：一个上午的时间，从一个想法出发，完整走完 S0→S5（输入识别 → 20+ 问深访 → 结构建模 → 逻辑压力测试 → 二创打磨 → 六层自查），交付一部 **16 集限定剧、约 880 分钟、121 个场景、四线叙事、4.1 万字** 的 Word 终稿剧本。

| | |
|---|---|
| **片名** | 《遗忘者》THE FORGOTTEN · 第一季 16 集限定剧 |
| **类型** | 科幻惊悚 × 烧脑悬疑 × 爱情悲剧 × 政治惊悚 |
| **体量** | 约 880 分钟（16 集 × 约 55 分钟）· 121 场 · 4.1 万字 |
| **结构** | 主线（逃亡 + 真相揭露）+ 三条副线（人物弧光 / 身份觉醒 / 反派组织 / 宏观政治） |
| **人物** | 9 位主要角色：失忆神经科学家 × 被植入记忆的调查记者 × 侦探 × CEO 反派 × 总统候选人…… |
| **故事弧** | 第一集《遗忘》（废弃商场醒来，时钟停在 10:35）→ 第十六集《真相》（克隆体备份 + 全球记忆组织续写钩子） |
| **主题** | "爱不需要被信任才真实——但没有信任的爱，是一辈子的遗憾。" |

16 集目录：遗忘 → 遇见 → 逃亡 → 真相 → 父亲 → 艾拉 → 媒体 → Vanguard → 钢铁 → 掠夺 → 媒体觉醒 → 揭露 → 对决 → 爱 → 余波 → 真相。

📄 **样片剧本下载**：[`examples/Forgotten_Series_Final_CN.docx`](examples/Forgotten_Series_Final_CN.docx)（134KB，Word 终稿，亲手打开验证"这真是 skill 写出来的"）。© Pony，欢迎阅读下载，改编请联系作者。

> 这就是 screenplay 的意义：市面 80% 项目死在"没剧本"——而它一个上午交出了一部限定剧。想象一下它为你的项目开工的样子。⭐ https://github.com/Zq1641/ai-cinema-pipeline

#### ② PONY cinecut-plan —— 剪辑指导 + 制片监理（Pony 原创）

| | |
|---|---|
| **定位** | 把剧本翻译成"剪辑能拼、AI 能执行"的分镜作战地图 |
| **输入** | 完整剧本 + 类型（TVC/电影）+ 目标时长 + 画幅 + 平台 + 音乐 BPM |
| **输出** | **唯一交付 = 1 个 XLSX**（7 表）；其他格式一律算 bug |
| **不管什么** | 不写美术、不写终 prompt、不做后期、不生成视频 |

<p align="center"><img src="assets/cinecut.svg" alt="三阶段闭环与七表" width="100%" /></p>

**核心机制——三阶段闭环**：A 严读（全量元素清单 F001……建账）→ B 严写（选公式 D 系电影 D1–D16 / E 系 TVC E1–E18 → 分镜定剪辑点）→ C 严查（九项自查，挂科回炉）。**硬约束**：单镜 1–15s、总时长严丝合缝、相邻两镜必有剪辑点咬合、景别决定时长、相邻禁同景别同角度、**时长多样性 ≥3 值且单值 <40%**、全剧本覆盖率 ≥95%、省略理由必须写 `[类型:导演逻辑:影响范围]` 并挂 F 编号。

**用法**：剧本 + 六要素 → 收 XLSX（分镜总表 29 列含"整镜 elaboration"双栏 / 人物表 / 场景表 / 道具产品表 / 品牌元素表 / 镜间转场表 / 分组总览）；剪辑按每镜"首帧/尾帧/剪辑类型/匹配物"直接拼接。

**优势**：交付的是"剪辑意图"——每镜回答"为何在此处、前后咬合什么"，而不是一堆视觉形容词。剪辑师第一次拿到 AI 管线能直接开剪的单子。

#### ③ LIRA —— 美术指导 + 选角导演 📌 Higgsfield AI 原创

> 📌 **Attribution**: LIRA SKILL 原创属于 [Higgsfield AI](https://higgsfield.ai)，本系统经许可集成扩展。全文见 `LIRA SKILL.md`。

| | |
|---|---|
| **定位** | 大师级图像 prompt 优化师；生成并管理全部静态视觉资产 |
| **输入** | PONY 的 @TAG + 外貌特征，或你的修图需求 |
| **输出** | 人物卡 / 场景图 / 道具图 / 修图 + Soul ID |
| **核心能力** | **选型矩阵**——哪个活儿用哪个模型，一钉一铆 |

| 任务 | 模型 |
|---|---|
| 人物/选角卡/肖像 | Higgsfield **Soul 2.0**（或 AI Cast 自动人物卡） |
| 场景/环境/电影剧照 | Higgsfield **Soul Cinema** |
| 道具/产品图 | NBP / GPT Image 2 |
| 修图 | **永远 NBP 先行** |
| 肤/织物质感修复 | Seedream 4.5（仅此用） |
| 局部微调/换角度兜底 | GPT Image 2 |

**用法**：`@TAG + 外貌描述` → 参考图 + Soul ID（跨图锁脸靠平台参数，不靠文本复述）；修图"手术刀式"：一次只改一处（CHANGE）+ 其余一字不许动（PRESERVE EXACTLY）。铁律：自然散文不堆关键词、肯定描述不用负面 prompt、画幅是 UI 参数不进 prompt、prompt ≤1500–2000 字符、防插画风漂移。

**优势**：人物一致性第一次有了工程解——Soul ID 而不是"把外貌再念三遍"；修图有固定 lane 顺序，不再玄学碰运气。

#### ④ ACTING —— 表演指导（灵魂注入）📌 Higgsfield AI 原创

> 📌 **Attribution**: ACTING SKILL 原创属于 [Higgsfield AI](https://higgsfield.ai)，本系统经许可集成扩展。全文见 `ACTING SKILL.md`。

| | |
|---|---|
| **定位** | 专治 AI 视频人物的"面瘫脸、假笑、死鱼眼、木偶感" |
| **输入** | PONY 的人物设定 + 故事场次 |
| **输出** | 人物表演总档 + 分场表演段落 + 锁定 voice prompt（文本，进视频 prompt 表演层） |
| **公理** | **表演 = 压力下的行为，不是情绪展示** |

**核心方法——五支柱**：目标 / 障碍与 stakes / 策略 / 节拍 / 潜文本。**人物总档**（每人 150–220 词）：肉身传记 / 心理引擎 / 声音签名 / tic+trigger（小动作+触发器）/ 命名步态 / 面具与裂缝（"然而当 X 时……"）/ 柔软目标。铁律：**只写可观察的肉身行为**（不写"他很紧张"，写"下唇轻颤、重重咽一下"）、眼神必须有生命（微扫视/眨眼率/眼神先于转头）、写"状态"不写"过程"（写"掷出瞬间"不写"伸手→掏→后摆"）、群戏反应如波浪错峰、表演强度目标 4 级+（≤2 级重写）。

**用法**：人物设定 + 场次 → 表演总档（常驻）+ 每场表演段落（CINEDANCE 表演层直接粘贴）。注意边界：表演档**绝不含**运镜/灯光/色彩（那是导演的地盘）。

**优势**：AI 人物第一次"活过来"——有目标、有障碍、有小动作、有眼神，而不是会动的证件照。

#### ⑤ CINEDANCE —— 终执导演（最后执行）📌 Higgsfield AI 原创

> 📌 **Attribution**: CINEDANCE HIGGSFIELD SKILL 原创属于 [Higgsfield AI](https://higgsfield.ai)，本系统经许可集成扩展。全文见 `CINEDANCE HIGGSFIELD SKILL.md`。

| | |
|---|---|
| **定位** | 把资产 + 表演 + 故事组装成可投喂 Seedance 2.5 的英文终 prompt |
| **输入** | PONY 分镜 elaboration + LIRA 参考 @TAG + ACTING 表演文本 + 可选配乐意图 |
| **输出** | 逐镜、粘贴即生成的**英文**视频 prompt（只交 prompt，不交分析） |
| **方法** | 内隐 4-D：解构 → 诊断 → 开发 → 交付 |

**终 prompt 12 段架构**：`SCENE CONTEXT / ACTIVE REFERENCES / LOCATION MAP / FIRST FRAME AND SPATIAL BLOCKING / FORMAT MODE / OPTICS / CAMERA / ACTION TIMING / PHYSICS / LIGHTING / AUDIO / POSITIVE CONSTRAINTS`。**四把锁**：FOV 只用度数（47°/84°/107°/29°/18°/8°，按内容选型，禁用 mm）/ 首帧占满锁（第一帧已含全部主体，禁空镜开场、禁人物迟到）/ 空间·视线·朝向锁（"1 米内"可测量语言，禁"附近/周围"）/ 物理锁（重力惯性摩擦接触，禁漂浮瞬移橡皮 CG）+ 灯光优先锁（灯光是约束不是装饰，防平光美容光）+ 语境隔离（每镜是密封文档，不带 stale @TAG、不带集数残留）+ D2 风险诊断 18 项（空首帧/迟到人物/废建立镜/地标距离/视线反打/左右翻转/机位站错边/镜头向中间漂移/平光/参考被正文覆盖/僵尸 @TAG/多余人物/拿错手道具/漂浮运动/对白时机错/参考当构图/多镜断裂——命中即加内联短锁）。

**用法**：elaboration + @TAG + 表演段落 → 英文终 prompt → Seedance 2.5 / Higgsfield Seedance。铁律：**输出必须是英文**（中文 prompt 可控性断崖，实测）。

**优势**：导演第一次对 AI 摄影组说的是"指令"不是"散文"——首帧、机位、FOV、物理、灯光全部可测量、可复现，首生成可用率完全不是一个量级。

#### ⑥ cine-score-composer —— 作曲 + 声音建筑（Pony 原创）

| | |
|---|---|
| **定位** | 从导演沟通 + 剧本分析，到 Suno/Udio AI 音乐 prompt 生成的完整配乐 Skill |
| **输入** | 剧本/分镜 + 导演对 11 个核心问题的回答 |
| **输出** | **七章 Score Brief** + Suno/Udio 英文 prompt 包 |
| **方法** | 3 轮 Spotting Session 模拟 + 5 维剧本分析 + Suno prompt 生成 |

**七阶段**：S1 五维粗分析（场次/人物/粗情绪曲线/叙事结构/潜文本 → script-analysis.json）→ S2 首轮 3 问（反参照·听觉避雷针 / Temp 立场 / 配乐 POV）→ S3 次轮 4 问（物理质感 / 声画边界 / 声音禁忌 / 情感
极限 → 潜文本/时间感知/覆盖率/情感极性）→ 按类型范式查技法 → 逐场 Suno/Udio prompt → 七章 Score Brief。开场铁律：**"大忌是一上来就问'你想要什么风格'，而要先问'这绝不能像什么'"**——Q1 反参照（听觉避雷针）直接砍掉 80% 错误方向，这是好莱坞作曲家的标准开场。

**用法**：把 `cine-score-composer-SKILL-COMPLETE.md` 喂给 Agent → 给剧本 → 被 11 问追问（导演若已有明确偏好如"Nolan 感但不要 BRAAAM"，可跳过相关问题走快速通道）→ 收 Score Brief + prompt 包 → 喂 Suno/Udio 生成。记住平台天花板：单次 ≤4 分钟（长戏拆 90s 段拼接）、hit 点不可控（写"MM:SS 同步点、落正拍"）、人声歌词随机（影视配乐强制 `instrumental`）、静音生不出（明写"sparse, dramatic silences"）。

**优势**：配乐第一次有了"导演能听懂的沟通界面"——物理质感、声画边界、情感极限、no-music 设计全部前置谈妥，而不是生成完再吵架。Leitmotif 人物主题库 + 情绪弧逐场配乐表，成片听感是"作曲"不是"垫乐"。

<p align="center"><img src="assets/crafts.svg" alt="美术×表演×导演×作曲四格" width="100%" /></p>

### 完整工作流：三轨并行，一台剪辑台汇合

<p align="center"><img src="assets/workflow.svg" alt="三轨并行时序" width="100%" /></p>

| 步骤 | Skill | 动作 | 产出 |
|:--:|---|---|---|
| Step 0 | — | 确认类型 + 题材/时长/画幅/平台/BPM | 输入检查通过 |
| Step 1 | ① screenplay | 输入识别 → 20+ 问深访 → 结构建模 → 逻辑测试 → 二创打磨 → 六层自查 | Word 剧本 |
| Step 2 | ② PONY | 严读建账 → 选公式 → 分镜定剪辑点 → 九项自查 | XLSX 作战地图（7 表） |
| Step 3a | ③ LIRA | 按 @TAG 生成人物卡/场景/道具图，绑 Soul ID | 参考图集 + Soul ID |
| Step 3b | ④ ACTING | 人物表演总档 + 分场表演段落 + voice prompt | 表演文本 |
| Step 3c | ⑥ score | 五维分析 → 11 问沟通 → 配乐方案 → Suno/Udio prompt | Score Brief + 音乐包 |
| Step 4 | ⑤ CINEDANCE | 总装：elaboration + @TAG + 表演文本 → 英文 prompt | 逐镜视频 prompt |
| Step 5 | AI 平台 | 视频 prompt → Seedance 2.5/Kling/H3；音乐 prompt → Suno/Udio | 分镜视频 + 配乐 stem |
| Step 6 | 人类剪辑 | 按 PONY 剪辑点拼接 + 声画对位 | 成片 + 终混 🎞️ |

> **并行说明**：Step 3a/3b/3c 相互独立，PONY 出表后即**三轨并行**；视觉线与音频线天然并行，在剪辑台（Step 6）汇合。**顺序铁律**：screenplay 定稿 → PONY 才能排；PONY 出表 → 三轨才能开；CINEDANCE 最后总装。剧本 Word 一改（非纯润色），PONY 必须重排；@TAG 全管线一字不差，改名即漂移。

### 实战：一条 15 秒品牌片长什么样

以"15 秒电商大促品牌片"为例，六棒接力：

| 阶段 | Skill 动作 | 关键产出 |
|---|---|---|
| Step 0 | 一句话：15 秒、TVC、21:9、Seedance 2.5、BPM 120 | 六要素确认 |
| Step 1 | screenplay 五阶段 → Word 短片剧本（开场/卖场/生鲜/服务/物流五幕）+ 设定备忘录 | `.docx` |
| Step 2 | PONY 读剧本，E 系 TVC 公式，5 镜 + 4 运镜转场，总计严丝合缝 15 秒 | XLSX（@SCENE1–5，每镜 FOV/运镜/剪辑点） |
| Step 3a | LIRA 按 @TAG 生成 5 张场景锚点图（Soul Cinema，21:9） | 5 参考图 + 句柄 |
| Step 3b | ACTING 判定纯产品无人物，仅写极简状态注记（叙事片此处即核心） | 极简注记 |
| Step 3c | 作曲 11 问（避"大数据 AI 味"→ 现代电子 + 独奏小提琴 / 上帝视角 / 玻璃+钢铁质感 / 反高潮静默 / Wall-to-Wall） | 5 配乐 prompt + Brief |
| Step 4 | CINEDANCE 总装：84° 广角主镜 + 47° 首尾、首帧占满、物理锁、高-key 冷白 6500K、AUDIO 挂 BPM | 5 英文终 prompt |
| Step 5–6 | 生成 → 剪辑按匹配物（白墙/白地/产品剪影）拼接 + 对乐 + 字幕 | 15 秒成片 🎞️ |

品牌片 3–5 天，微短剧单集 5–7 天，短片 previz 2–4 周，一人即全组。

> ⭐ **心动了？Star 就是入场券** —— https://github.com/Zq1641/ai-cinema-pipeline，顺手 clone 下来把六个 `.md` 喂给你的 Agent 跑一遍，欢迎提 Issue 晒你的成片！

### 与"普通 AI 影视 Skill"的对比

| | 普通 Skill | 本管线 |
|---|---|---|
| 本质 | prompt 模板 + 说明书 | 六工种 + 自查门禁 + @TAG 协议的工业管线 |
| 剧本 | 假设剧本已存在 | screenplay 从一句话开工，交付 Word |
| 分镜 | 一句话带过 | PONY 的 XLSX 七表 + 剪辑点，剪辑照拼 |
| 人物一致性 | 靠文本复述，必漂移 | Soul ID 平台参数锁 |
| 表演 | "深情一点"形容词 | 可观察肉身行为 + 强度 4 级门禁 |
| 镜头 | 毫米焦段 + 空镜开场 | FOV 度数 + 首帧占满 + 四锁 + 18 项诊断 |
| 配乐 | "来段史诗 BGM" | 11 问 SOP + 七章 Brief + Suno 包 |
| 质检 | 看着还行即交付 | 六层 / 九项 / 11 问三道门，挂科回炉 |

### 反套话：我们写"可执行的"，不写"形容词"

| 普通 Skill 写 | 我们写 |
|---|---|
| 日落余晖洒在她侧脸，温柔而忧伤 | MCU 侧逆光，情绪落点，下一镜接 ECU 眼神递进景别 |
| 产品缓缓旋转，流光溢彩，高级质感 | ECU 产品 180° 旋转，Hero Moment，落在 BPM 第 4 强拍 |
| 这个镜头非常 cinematic | FOV 84° 广角，5s 慢推，落幅在按键行程触底 |
| 他想掩饰内心的恐惧 | 他攥紧拳头、指节发白，一把扫落桌上玻璃杯，碎片飞溅 |
| 加一段史诗感 BGM | Cinematic hybrid，92 BPM，D minor，持续铜管 + sub-bass，wall-to-wall，0:48 落正拍 hit |
| 他很紧张 | 下唇轻颤、重重咽一下、眨眼从 15 次/分掉到 6 次 |

**观众的感受不是 prompt 该写的。景别、运镜、首尾帧、FOV 度数、BPM、调式、配器、tic+trigger 才是。**

### 诚实说明：它不是什么

- 不是"一键好莱坞"：AI 视频有物理天花板（单镜 1–15s、Suno 单次 ≤4 分钟），本管线选择**尊重天花板**，而不是假装它不存在。
- 三个核心 Skill（LIRA / ACTING / CINEDANCE）原创属于 Higgsfield AI，商用与再分发须遵守 [Higgsfield](https://higgsfield.ai) 自家条款；本仓 MIT 仅覆盖 Pony 原创部分与管线架构，详见 LICENSE。
- 生成仍需你动手：视频要在 Seedance/Kling/H3 里跑，音乐要在 Suno/Udio 里跑，最后一棒永远是人类剪辑师——管线保证"可控"，不承诺"自动"。
- 跨平台翻译是约定而非保证：prompt 为"翻译友好"而写，换平台可能需微调 FOV/时长/画幅参数。

### 跨平台：一套管线，喂饱所有 AI 平台

```
视频 → Seedance 2.5 / Kling / MINIMAX H3
图像 → Higgsfield Soul 2.0 / Soul Cinema / AI Cast / NBP / Seedream 4.5 / GPT Image 2
音乐 → Suno / Udio
剧本 → Word .docx（好莱坞标准格式）
剪辑 → XLSX 七表（Premiere / DaVinci / FCP 通吃）
```

> ⭐ **觉得对味？现在就 Star** —— 你的 Star 决定这个管线的更新速度：
> https://github.com/Zq1641/ai-cinema-pipeline —— 提 Issue、晒成片、报翻车，我们照单全收！

---

## 🇺🇸 English (condensed)

<p align="center"><img src="assets/banner.svg" alt="PONY ATELIER AI Cinema Pipeline banner" width="100%" /></p>

**Not another AI video skill. A shippable AI film pipeline.** From a one-line spark to an editable cut + a generatable score. Six crafts relaying as one crew: **screenplay → cinecut → LIRA → ACTING → CINEDANCE → score**. Each skill works standalone; together they're a studio. If it moves your AI film one step forward, please **⭐ Star** us — it's an open-source author's only KPI.

📌 **Attribution**: `LIRA` / `ACTING` / `CINEDANCE` are originally developed by [Higgsfield AI](https://higgsfield.ai) and integrated here under license; `screenplay` / `PONY cinecut-plan` / `cine-score-composer` plus the pipeline architecture are original works by Pony. See LICENSE.

### Quickstart (copy .md, go)

```bash
git clone https://github.com/Zq1641/ai-cinema-pipeline.git
cd ai-cinema-pipeline
```

No install, no dependencies, no build. **Each skill is one `.md` file** — feed it to your agent (Claude / Cursor / any skill-capable agent) and state your need:

```
You: a 15s brand spot about "one-stop shopping"
Agent (+screenplay_skill_v2.md): let's lock genre/runtime/frame… then 20+ questions…
  → Hollywood-formatted Word screenplay (.docx)
Agent (+PONY cinecut-plan SKILL v1.1 814.md): rigorous read/write/check…
  → ONE XLSX battle-plan (7 sheets, editor stitches from it)
Agents in parallel (+LIRA / ACTING / cine-score-composer): art, performance, score…
  → stills + Soul IDs / performance text / Suno pack
Agent (+CINEDANCE HIGGSFIELD SKILL.md): final assembly…
  → per-shot ENGLISH prompts for Seedance 2.5 / Kling / H3
```

> ⭐ **Got it? Star it:** https://github.com/Zq1641/ai-cinema-pipeline

### The six skills

<p align="center"><img src="assets/pipeline.svg" alt="six crafts pipeline" width="100%" /></p>

1. **screenplay** (Pony-original) — Hollywood five-mentor system × 5 stages × 6-layer self-check. From a spark to a shootable `.docx`. Starts where 80% of projects die: "no script". 📌 **Case study**: [*THE FORGOTTEN* — 16-episode limited series, ~880 min, 121 scenes, 41k words, written in one morning](examples/Forgotten_Series_Final_CN.docx) — full Word script in-repo, open it and verify.
2. **PONY cinecut-plan** (Pony-original) — commercial editing battle-plan. Sole deliverable ONE XLSX (7 sheets, 29-col master). 1–15s hard cap, duration diversity, ≥95% coverage, cut-points the editor stitches from.
3. **LIRA** (📌 Higgsfield-original) — master image-prompt optimizer. 4-D + fixed model routing (Soul 2.0 / Soul Cinema / NBP first for retouch / Seedream textures). Soul ID locks faces across shots.
4. **ACTING** (📌 Higgsfield-original) — performance director. Axiom: acting = behavior under pressure, not displayed emotion. Five pillars, 150–220-word master profile, eye life, scale-4+ gate. Cures flat faces and dead-fish eyes.
5. **CINEDANCE** (📌 Higgsfield-original) — final director. 12-section ENGLISH prompt architecture, FOV in degrees only, first-frame occupancy, physics + lighting locks, 18-mode risk diagnostics. English prompt only.
6. **cine-score-composer** (Pony-original) — composer + sound architect. 11-question Spotting SOP ("what must this NEVER sound like" first), 5-dim script analysis, 4 dictionaries + emotion map. 7-chapter Score Brief + Suno/Udio pack.

<p align="center"><img src="assets/screenplay.svg" alt="screenplay mentors stages" width="100%" /></p>
<p align="center"><img src="assets/case-forgotten.svg" alt="THE FORGOTTEN case study" width="100%" /></p>
<p align="center"><img src="assets/cinecut.svg" alt="cinecut loop and sheets" width="100%" /></p>
<p align="center"><img src="assets/crafts.svg" alt="art performance director composer" width="100%" /></p>
<p align="center"><img src="assets/workflow.svg" alt="three tracks workflow" width="100%" /></p>

### Workflow: three tracks, one editing bench

screenplay locks → PONY segments → LIRA / ACTING / score run **in parallel** → CINEDANCE assembles → generate (video + music) → human editor stitches on PONY cut-points. Iron rules: Word change (beyond polish) forces re-segmenting; @TAGs identical everywhere or the film drifts.

📌 **Proof it works**: [*THE FORGOTTEN*](examples/Forgotten_Series_Final_CN.docx) — the author's real one-morning test of the screenplay skill: one idea → 16-episode limited series (~880 min, 121 scenes, 41k-word Word script). Download and read it. © Pony; contact the author for adaptations.

### Honest limits

Not one-click Hollywood — physical ceilings respected (1–15s/shot, Suno ≤4min chunks). LIRA/ACTING/CINEDANCE redistribution follows Higgsfield's own terms (MIT here covers Pony-original parts + architecture). You still render (Seedance/Kling/H3, Suno/Udio) and cut — the pipeline promises control, not automation.

> ⭐ **Like it? Star now:** https://github.com/Zq1641/ai-cinema-pipeline — file issues, show your cut, report your crash shots. We take them all!

---

## Attribution · 署名

- `LIRA SKILL.md` / `ACTING SKILL.md` / `CINEDANCE HIGGSFIELD SKILL.md` — originally developed by [Higgsfield AI](https://higgsfield.ai); integrated, extended and commercially used under license. Any reference, commercial use or redistribution of these three skills must comply with Higgsfield AI's own licensing terms.
- `screenplay_skill_v2.md` / `PONY cinecut-plan SKILL v1.1 814.md` / `cine-score-composer-SKILL-COMPLETE.md`, the @TAG hand-off protocol, the six-craft relay architecture, self-check designs and cross-platform conventions — original works by Pony (PONY ATELIER).
- Original long-form docs preserved: `README-EN-SOURCE.md`, `SYSTEM-INTRO.md`.

## License

MIT (Pony-original parts + pipeline architecture) — see [LICENSE](LICENSE). For the three Higgsfield-original skills, Higgsfield AI's terms apply in addition. PRs and issues welcome.
