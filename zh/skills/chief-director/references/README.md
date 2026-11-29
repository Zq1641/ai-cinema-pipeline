# 好莱坞工业级导演 Skill 完整知识库（PONY ATELIER · 全 10 卷教科书总典）

> 本知识库依据 **美国导演工会（DGA）全周期能力标准**、**好莱坞六大制片厂与 VES/ASC/ACE/MPSE 工业手册**、**`chief-director` 门禁终审协议** 以及 **PONY ATELIER AI Cinema Pipeline v2.1** 架构整理，已完整融合摄影调度、剪辑后期、Editroom MCP、剧本二度创作、AIGC 全模态质检与总导演门禁标准模板，是可直接挂载为 **`chief-director` Skill 底层 `references/`** 的终极专业知识库。

---

## 一、好莱坞杰出导演 12 大核心技能全景图

| 周期 | 核心技能模块 | 导演的本质职责 | 归口卷号 |
|---|---|---|---|
| **前期开发** | `SK-01` 剧本诊断与二度创作<br>`SK-02` 商业提案 Pitch Deck<br>`SK-03` 视觉世界观、美术服化道与色彩脚本<br>`SK-04` 选角与化学反应测试 | 抓出故事脊椎与潜台词；用 12 页 Lookbook 赢取绿灯；制定全片美学宪法；选出“不用演就像角色”的灵魂演员 | **Vol. 01**<br>**Vol. 02**<br>**Vol. 03** |
| **拍摄执行** | `SK-05` 排练与四大表演学派调教急救<br>`SK-06` 光学构图、视角与光比控制<br>`SK-07` 空间场面调度与几何机位<br>`SK-08` 类型片公式与预告片/TVC/竖屏语法<br>`SK-09` DGA 片场统筹、保天与危机救火<br>`SK-10` VFX 视效监制与 Blender 白模 Previs | 禁用结果词，用动作动词和物理调度调教演员；掌控 36mm 焦段、轴线与合法越轴；驱动 `SC-01`~`SC-16` 场景公式；管住进度与特效数据 | **Vol. 03**<br>**Vol. 04**<br>**Vol. 05**<br>**Vol. 06** |
| **后期与门禁** | `SK-11` 剪辑前置、蒙太奇、希翁声画与后期掌控<br>`SK-12` AIGC 排雷、G0–G8 门禁终审与交付总控 | 杀死心头爱、读懂试映会、破除 Temp Love、督战 ADR/Foley/DI；执行 AIGC 瑕疵排查、20 项 QC 与 `G0–G8` 放行/打回裁决 | **Vol. 07**<br>**Vol. 08**<br>**Vol. 09 / 10** |

---

## 二、全 10 卷知识库完整目录与 Skill 渐进式加载索引

| 卷号 | 文档名称 | 核心覆盖内容 | 直接赋能下游 Skill / 门禁关口 |
|---|---|---|---|
| **Vol. 01** | [01-导演核心能力模型、商业提案与剧本二度创作手册.md](./01-%E5%AF%BC%E6%BC%94%E6%A0%B8%E5%BF%83%E8%83%BD%E5%8A%9B%E6%A8%A1%E5%9E%8B%E3%80%81%E5%95%86%E4%B8%9A%E6%8F%90%E6%A1%88%E4%B8%8E%E5%89%A7%E6%9C%AC%E4%BA%8C%E5%BA%A6%E5%88%9B%E4%BD%9C%E6%89%8B%E5%86%8C.md) | 12 大能力矩阵、12 页 Pitch Deck、剧本医生剪枝与 1 页/分钟控速、文字→视听五层翻译引擎、Mamet/Lumet/Mackendrick/Weston 拆戏法、《视听规则宪章》与 **60 条 Show Don't Tell 字典** | **`G0 / G1`**<br>`chief-director`<br>`01-screenplay` |
| **Vol. 02** | [02-视觉结构、美术服化道世界观圣经与色彩脚本手册.md](./02-%E8%A7%86%E8%A7%89%E7%BB%93%E6%9E%84%E3%80%81%E7%BE%8E%E6%9C%AF%E6%9C%8D%E5%8C%96%E9%81%93%E4%B8%96%E7%95%8C%E8%A7%82%E5%9C%A3%E7%BB%8F%E4%B8%8E%E8%89%B2%E5%BD%A9%E8%84%9A%E6%9C%AC%E6%89%8B%E5%86%8C.md) | 《视觉世界观圣经》6 章标准、Tone Meeting、服装退化弧光、契诃夫之枪埋线、Bruce Block 七大视觉成分与强度曲线、8 大商业色彩配方与光比 | **`G0 / G1 / G3`**<br>`chief-director`<br>`03-lira-image` |
| **Vol. 03** | [03-选角、围读排练、现场演员调教与表演急救手册.md](./03-%E9%80%89%E8%A7%92%E3%80%81%E5%9B%B4%E8%AF%BB%E6%8E%92%E7%BB%83%E3%80%81%E7%8E%B0%E5%9C%BA%E6%BC%94%E5%91%98%E8%B0%83%E6%95%99%E4%B8%8E%E8%A1%A8%E6%BC%94%E6%80%A5%E6%95%91%E6%89%8B%E5%86%8C.md) | 三轮试戏与 Chemistry Read、围读四大探针、排练三阶段与反过度排练、斯坦尼/梅斯纳/方法/查布克四学派沟通话术、**片场与 AI 演员急救 12 招** | **`G3`**<br>`chief-director`<br>`04-acting-system` |
| **Vol. 04** | [04-好莱坞摄影光学、场面调度与空间几何公式手册.md](./04-%E5%A5%BD%E8%8E%B1%E5%9D%9E%E6%91%84%E5%BD%B1%E5%85%89%E5%AD%A6%E3%80%81%E5%9C%BA%E9%9D%A2%E8%B0%83%E5%BA%A6%E4%B8%8E%E7%A9%BA%E9%97%B4%E5%87%A0%E4%BD%95%E5%85%AC%E5%BC%8F%E6%89%8B%E5%86%8C.md) | 三层纵深构图、36mm↔FOV 公式、POV 五阶梯与**特写稀缺铁律**、10 动/5 静红线、狄金斯/卢贝兹基/威利斯光影、阿里洪三角形与 **5 种合法越轴**、五大调度大师公式 | **`G2 / G4`**<br>`07-cinematographer-blender`<br>`05-cinedance-director` |
| **Vol. 05** | [05-全球商业类型片镜头公式、大师流派与新媒体视听全书.md](./05-%E5%85%A8%E7%90%83%E5%95%86%E4%B8%9A%E7%B1%BB%E5%9E%8B%E7%89%87%E9%95%9C%E5%A4%B4%E5%85%AC%E5%BC%8F%E3%80%81%E5%A4%A7%E5%B8%88%E6%B5%81%E6%B4%BE%E4%B8%8E%E6%96%B0%E5%AA%92%E4%BD%93%E8%A7%86%E5%90%AC%E5%85%A8%E4%B9%A6.md) | **16 大高频商业场景公式（`SC-01`~`SC-16`）**、20+ 全球导演与工作室配方（好莱坞×Pixar×ILM×A24×日韩×华语）、150 秒预告片/TVC/9:16 竖屏微短剧工业算法 | **`G1 / G2`**<br>`02-pony-cinecut-plan`<br>`05-cinedance-director` |
| **Vol. 06** | [06-片场领导力、制片统筹、VFX视效与3D白模Previs实操手册.md](./06-%E7%89%87%E5%9C%BA%E9%A2%86%E5%AF%BC%E5%8A%9B%E3%80%81%E5%88%B6%E7%89%87%E7%BB%9F%E7%AD%B9%E3%80%81VFX%E8%A7%86%E6%95%88%E4%B8%8E3D%E7%99%BD%E6%A8%A1Previs%E5%AE%9E%E6%93%8D%E6%89%8B%E5%86%8C.md) | DGA 指挥链、统筹拆表与 Stripboard、Making Your Days 砍镜算法、场记连戏、**8 大片场危机急救**、VES 绿幕/HDRI/LED 虚拟棚、**Blender `blenderwright` MCP 与模式 2 V2V 四件套** | **`G4 / G5`**<br>`00-cinema-pipeline`<br>`07-cinematographer-blender` |
| **Vol. 07** | [07-好莱坞剪辑思维、声画叙事、后期导演掌控与Editroom实战手册.md](./07-%E5%A5%BD%E8%8E%B1%E5%9D%9E%E5%89%AA%E8%BE%91%E6%80%9D%E7%BB%B4%E3%80%81%E5%A3%B0%E7%94%BB%E5%8F%99%E4%BA%8B%E3%80%81%E5%90%8E%E6%9C%9F%E5%AF%BC%E6%BC%94%E6%8E%8C%E6%8E%A7%E4%B8%8EEditroom%E5%AE%9E%E6%88%98%E6%89%8B%E5%86%8C.md) | 后期四阶段、杀心头爱、试映会诊断、破除 Temp Love、Spotting/ADR/Foley/DI、默奇六原则、诺兰谢泼德交叉、12 转场预埋、希翁声画、LUFS 标准、**Editroom 43 MCP 工具与 5 大配方** | **`G6 / G7`**<br>`06-cine-score-composer`<br>`08-editor-editroom` |
| **Vol. 08** | [08-Director-Skill执行引擎、质检门禁、实战范例与双语术语总典.md](./08-Director-Skill%E6%89%A7%E8%A1%8C%E5%BC%95%E6%93%8E%E3%80%81%E8%B4%A8%E6%A3%80%E9%97%A8%E7%A6%81%E3%80%81%E5%AE%9E%E6%88%98%E8%8C%83%E4%BE%8B%E4%B8%8E%E5%8F%8C%E8%AF%AD%E6%9C%AF%E8%AF%AD%E6%80%BB%E5%85%B8.md) | **12 步导演转化算法**、**20 项 QC 红线门禁**、雨夜便利店端到端教科书完整演练、下游 YAML 对接 Schema、权威教材清单与 **162 条双语术语总典** | **`chief-director` 引擎总纲** |
| **Vol. 09** | [09-AIGC瑕疵检测、技术交付规格与质量验收手册.md](./09-AIGC%E7%91%95%E7%96%B5%E6%A3%80%E6%B5%8B%E3%80%81%E6%8A%80%E6%9C%AF%E4%BA%A4%E4%BB%98%E8%A7%84%E6%A0%BC%E4%B8%8E%E8%B4%A8%E9%87%8F%E9%AA%8C%E6%94%B6%E6%89%8B%E5%86%8C.md) | **5 大类 23 项 AIGC 瑕疵码与定向修复指令**（图/视频/连戏/Blender V2V/音频）、3 轮抽卡止损树、全渠道技术交付矩阵、2026 Prompt 硬上限与标准归档结构 | **`G5 / G8`**<br>`chief-director` 验片与交付 |
| **Vol. 10** | [10-Chief-Director总导演Skill融合设计方案、门禁协议与标准模板.md](./10-Chief-Director%E6%80%BB%E5%AF%BC%E6%BC%94Skill%E8%9E%8D%E5%90%88%E8%AE%BE%E8%AE%A1%E6%96%B9%E6%A1%88%E3%80%81%E9%97%A8%E7%A6%81%E5%8D%8F%E8%AE%AE%E4%B8%8E%E6%A0%87%E5%87%86%E6%A8%A1%E6%9D%BF.md) | 原设计 8 大亮点留存、**7 大融合调整（统一用户前台入口 + 后台00机考引擎）**、**好莱坞译制片幽默人格与 10 组话术、避坑缺项雷达、三账本联动**、完整 `SKILL.md` 蓝图与 **4 套标准模板**（含 `PROJECT-MEMO.md`） | **`chief-director` 统一入口规范与模板库** |

---

## 三、Chief-Director 渐进式按需加载路由（防上下文爆炸规范）

- **G0 / G1（立项定调 & 文字转视听二度创作）** → 加载 `Vol. 10`（人格与模板）+ `Vol. 01` + `Vol. 02` + `Vol. 08`（12 步引擎）
- **G2 / G4（31 列分镜 & 3D Previs / 封口 Prompt 终审）** → 加载 `Vol. 04` + `Vol. 05` + `Vol. 06` + `Vol. 09`（字数预算）
- **G3（美术/表演/配乐并行资产终审）** → 加载 `Vol. 02` + `Vol. 03` + `Vol. 07`
- **G5（AIGC 音视频抽卡验片）** → 加载 `Vol. 09`（瑕疵码与 3 轮止损树）
- **G6 / G7 / G8（粗剪 / 精剪声画 / 母版交付验收）** → 加载 `Vol. 07` + `Vol. 09`（交付矩阵）+ `Vol. 08`（20 项 QC）

---

## 四、统一前台总导演 × 后台制片机考引擎融合架构

```mermaid
flowchart LR
    USER["用户 (制片大人)\n全程只对接统一入口"] <-->|"译制片幽默口语陪跑\n避坑预警 + 缺项提醒\n实时更新 PROJECT-MEMO.md"| CD["chief-director (唯一前台总导演)\n二度创作 + G0–G8门禁 + 亮点保护 + 仲裁"]
    CD <-->|"后台制片路由\nMode1/2 + 脚本机考"| S0["00-cinema-pipeline\n连续性账本 + 字数预算引擎"]
    CD --> S1["01-screenplay\n文学剧本"]
    S1 --> CD
    CD --> S2["02-pony-cinecut-plan\n31列分镜 + @TAG"]
    S2 --> G2{"G2 门禁\n00机考 + 总导演"}
    G2 -->|"放行"| P3["并行 Stage 3\n03-LIRA + 04-ACTING + 06-SCORE"]
    P3 --> G3{"G3 门禁"}
    G3 -->|"放行"| M2{"Mode 2?\n有Blender"}
    M2 -->|"是"| S7["07-cinematographer-blender\n白模 Previs"]
    M2 -->|"否"| S5["05-cinedance-director\nT2V/I2V 封口装配"]
    S7 --> S5["05-cinedance-director\nMode 2 V2V 四件套"]
    S5 --> G45{"G4/G5 门禁\nPrompt机考 + AIGC验片"}
    G45 -->|"放行"| S8["08-editor-editroom\nEditroom 自动剪辑调色混音"]
    S8 --> G68{"G6–G8 门禁\n粗剪/声画/LUFS交付"}
    G68 -->|"已交付"| OUT["成片母版 + 三账本归档"]
```
