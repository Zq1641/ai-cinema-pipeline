# PONY ATELIER · AI Cinema Pipeline v3.2

<p align="center">
  <img src="assets/banner.svg" alt="PONY ATELIER · AI Cinema Pipeline v3.2 — From a One-Line Spark to a Shippable Master Film" width="100%" />
</p>

<p align="center">
  <a href="https://zq1641.github.io/ai-cinema-pipeline/"><img src="https://img.shields.io/badge/🎬_Interactive_Docs_%26_Tutorial-Live_Site-E5A93C?style=for-the-badge" alt="Interactive Tutorial Site" /></a>
  <a href="examples/rain-courier-45s/README.md"><img src="https://img.shields.io/badge/📦_Verified_45s_Demo-.docx_%2B_.xlsx-3DD68C?style=for-the-badge" alt="Verified 45s Demo" /></a>
  <a href="README_ZH.md"><img src="https://img.shields.io/badge/🇨🇳_中文介绍-README__ZH.md-red?style=for-the-badge" alt="中文介绍" /></a>
  <a href="en/README.md"><img src="https://img.shields.io/badge/🇺🇸_English_Edition-en%2F-blue?style=for-the-badge" alt="English Edition" /></a>
  <a href="zh/README.md"><img src="https://img.shields.io/badge/🇨🇳_中文全栈-zh%2F-orange?style=for-the-badge" alt="Chinese Edition" /></a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT" /></a>
  <img src="https://img.shields.io/badge/skills-11%20(1%20Front--Office%20%2B%2010%20Crafts)-blue" alt="11 Skills" />
  <img src="https://img.shields.io/badge/segments-4--30s%20Sequences%20%26%20One--Takes-purple" alt="4-30s Sequences" />
  <img src="https://img.shields.io/badge/spatial-@MAP__*%20Floorplans%20%2B%20@ROUTE__*%20Routes-orange" alt="MAP and ROUTE Maps" />
  <img src="https://img.shields.io/badge/footage-Pure%20Raw%20(Zero%20Baked%20Fades)-brightgreen" alt="Pure Raw Footage" />
  <img src="https://img.shields.io/badge/validators-17%20Python%20Scripts-yellow" alt="17 Validators" />
  <a href="https://github.com/Zq1641/ai-cinema-pipeline/stargazers"><img src="https://img.shields.io/github/stars/Zq1641/ai-cinema-pipeline?style=social" alt="stars" /></a>
</p>

> **Not another AI prompt template pack. A deterministic, gate-enforced AI film studio in Markdown + Python.**
>
> From a one-line logline (or any standalone creative step—story/novel writing, script doctoring, storyboard editing, asset/route mapping, prompt crafting, acting, scoring, Blender previs, infinite canvas wiring, or auto-editing) to a Hollywood-formatted **Screenplay (`.docx`)**, a unified **8-Sheet, 35-Column Master Production Workbook (`.xlsx`)** with mandatory **Dual-Format Character Asset Cards (`16:9 6-Grid` / `9:16 4-Grid` against fixed solid mid-gray + soft facial & crisp rim lighting)**, **`@MAP_*` top-down floorplans + `@ROUTE_*` per-scene protagonist blocking route maps**, optional **Color-Coded Lit Blender EEVEE** previs for signature 15–30s one-takes, optional **1:1 Infinite Canvas Orchestration (`09-canvas-orchestrator`, LibTV Desktop MCP)**, and optional **43-Tool Editroom MCP** assembly & mastering — fully localized in both **English (`en/`)** and **Chinese (`zh/`)**.

- 🇨🇳 **Looking for Chinese documentation?** Read **[🇨🇳 中文完整介绍（README_ZH.md）](README_ZH.md)** or jump straight into **[zh/README.md](zh/README.md)**.
- 🇺🇸 **English users**: Browse the **[Interactive Tutorial & G0–G8 Explorer](https://zq1641.github.io/ai-cinema-pipeline/)**, inspect the **[Verified 45s Starter Demo](examples/rain-courier-45s/README.md)**, or jump right into **[en/README.md](en/README.md)**.
- 📌 **Attribution**: Core foundations of `03-lira-image`, `04-acting-system`, and `05-cinedance-director` pay tribute to the original work by [Higgsfield AI](https://higgsfield.ai), and the v3.2 Character Asset Card atomic/pixel-verification workflow draws inspiration from the open-source [`character-asset-card`](https://github.com/GaryLauLGY/character-asset-card) methodology — surgically rebuilt by Pony for modern multi-platform routing (**Seedance 2.5**, **Seedream 5.5**, **Nano Banana Pro**, **Midjourney**, **Suno/Udio**). The `chief-director`, 10-Volume Knowledge Base, `00` QA Engine, `01-screenplay`, `02-pony-cinecut-plan`, `06-cine-score-composer`, `07-cinematographer-blender`, `08-editor-editroom`, `09-canvas-orchestrator`, and all 17 deterministic scripts are original architecture by **Pony (PONY ATELIER)** (see [NOTICE.md](NOTICE.md)).

---

## ⚡ 1-Line Install (30 Seconds)

Works directly in **Claude Code**, **Antigravity**, **Cursor**, and **Codex**:

```bash
# English full stack -> Claude Code (~/.claude/skills) + Python deps
curl -fsSL https://raw.githubusercontent.com/Zq1641/ai-cinema-pipeline/main/install.sh | bash -s -- --lang en --target claude --with-deps

# Or install into Cursor / Antigravity / Codex / All (add --lang zh for Chinese)
curl -fsSL https://raw.githubusercontent.com/Zq1641/ai-cinema-pipeline/main/install.sh | bash -s -- --lang en --target all --with-deps
```

Then open your AI agent and paste:
> *"Call `chief-director`: I want to direct a 45-second noir sci-fi short film about a courier protecting an amber glass vial in a flooded metro station. Let's align G0 and draft the screenplay."*

---

## 🎬 Real Shipped Films & Verified Showcase

### 1. Live-Action Showreel (4 Complete Short Films Directed End-to-End)

<p align="center">
  <img src="assets/showcase/showreel-preview.gif" alt="4 Shipped AI Horror & Suspense Short Films Showreel" width="100%" />
</p>

### 2. Real `BLENDER_EEVEE` 3D Previs ⟶ Live-Action V2V Proof (*Midnight Chopsticks*, S12 & S13)

<p align="center">
  <img src="assets/showcase/blender-previs-vs-live.gif" alt="Blender EEVEE 3D Previs vs Live-Action V2V Comparison" width="100%" />
</p>

### 3. Inspect the Real Production Packages ([`examples/folk-horror-anthology/`](examples/folk-horror-anthology/README.md))

<table>
<tr>
  <td align="center" width="25%">
    <img src="assets/showcase/poster-portrait.jpg" width="100%" alt="The Blinking Portrait" /><br/>
    <b>The Blinking Portrait</b> (90s)<br/>
    <a href="examples/folk-horror-anthology/The_Blinking_Portrait/全家福的眨眼_剧本.docx">.docx</a> ·
    <a href="examples/folk-horror-anthology/The_Blinking_Portrait/全家福的眨眼_AI制片总表.xlsx">.xlsx</a>
  </td>
  <td align="center" width="25%">
    <img src="assets/showcase/poster-chopsticks.jpg" width="100%" alt="Midnight Chopsticks" /><br/>
    <b>Midnight Chopsticks</b> (60s)<br/>
    <a href="examples/folk-horror-anthology/Midnight_Chopsticks/反插的筷子与空碗_剧本.docx">.docx</a> ·
    <a href="examples/folk-horror-anthology/Midnight_Chopsticks/反插的筷子与空碗_AI制片总表.xlsx">.xlsx</a>
  </td>
  <td align="center" width="25%">
    <img src="assets/showcase/poster-elevator.jpg" width="100%" alt="Elevator Passenger" /><br/>
    <b>Elevator Passenger</b> (60s)<br/>
    <a href="examples/folk-horror-anthology/Elevator_Passenger/电梯里的背身客_剧本.docx">.docx</a> ·
    <a href="examples/folk-horror-anthology/Elevator_Passenger/电梯里的背身客_AI制片总表.xlsx">.xlsx</a>
  </td>
  <td align="center" width="25%">
    <img src="assets/showcase/poster-peephole.jpg" width="100%" alt="Red Light Peephole" /><br/>
    <b>Red Light Peephole</b> (75s)<br/>
    <a href="examples/folk-horror-anthology/Red_Light_Peephole/门缝里的视线_剧本.docx">.docx</a> ·
    <a href="examples/folk-horror-anthology/Red_Light_Peephole/门缝里的视线_AI制片总表.xlsx">.xlsx</a>
  </td>
</tr>
</table>

> Plus a 5th canvas-orchestrated production ([`Midnight_Washbasin`](examples/folk-horror-anthology/Midnight_Washbasin/)) and our **v3.2 Starter Demo** (*"The Last Vial"*, `45s`, Gate 4 `Errors=0`) in [`examples/rain-courier-45s/`](examples/rain-courier-45s/README.md):

| Deliverable | Generated By | Direct Link & Verification |
|---|---|---|
| **Hollywood Screenplay** | `01-screenplay/scripts/export_screenplay_docx.py` | [`The_Last_Vial_Screenplay.docx`](examples/rain-courier-45s/The_Last_Vial_Screenplay.docx) (from [`script.md`](examples/rain-courier-45s/script.md)) |
| **8-Sheet Master Workbook** | `02-pony-cinecut-plan/scripts/generate_master_xlsx.py` | [`The_Last_Vial_AI_Production_Master.xlsx`](examples/rain-courier-45s/The_Last_Vial_AI_Production_Master.xlsx) (`16:9 6-Grid` card, `@MAP_*` + `@ROUTE_*`, `BLENDER_EEVEE` `S03`, pure raw Seedance 2.5 prompts) |
| **Gate 4 Validation** | `00-cinema-pipeline/scripts/validate_master_xlsx.py` | `[PASS] Stage=g4 \| Segments=5 \| Total=45.0s \| Errors=0` ([reproduce guide](examples/rain-courier-45s/README.md)) |

---

## Generic AI Video Prompts vs. AI Cinema Pipeline v3.2

| Dimension | Generic AI Video Prompts | PONY ATELIER · AI Cinema Pipeline v3.2 |
|---|---|---|
| **Continuity** | Props vanish & faces drift between cuts | Python-enforced `Incoming`/`Outgoing` prop locks + `16:9 6-Grid / 9:16 4-Grid` gray-studio Character Cards |
| **Spatial Blocking** | Random camera jumps & 180° axis breaks | Mandatory `@MAP_*` top-down floorplans + `@ROUTE_*` protagonist paths cited in every video prompt |
| **Editorial Readiness** | Generators bake black fades & dissolves into raw clips | **Pure Raw Footage Law** (blocks fades/dissolves while whitelisting negative guardrails) + `E001` empty-shot protection |
| **3D Previs & Post** | Blind prompt-and-pray on complex oners | On-demand lit color-coded `BLENDER_EEVEE` previs + 1:1 Infinite Canvas (`09`) + 43-tool Editroom MCP (`08`) |

---

## 1. What Real AIGC Filmmaking Problems Does It Solve?

Feed a generic "video prompt generator" a script and hit render. You get pretty 5-second clips that **cannot be edited into a movie**:

- Props vanish between cuts (a character holds a suitcase outside the door, then walks inside empty-handed).
- LLMs silently skip external `references/` sub-files under long context, collapsing rich cinematic blocking into lazy 4-line summaries.
- Agents rush from `01 -> 08` in a single unapproved pass, deleting atmospheric empty shots (`E001...`) to "save runtime."
- Forcing rigid `1–3s` micro-cuts shatters visual flow, while complex FPV fly-throughs or Steadicam scene transitions fail without 3D spatial lock.
- AI generators burn sloppy black frames, fades, and cross-dissolves directly into raw clips — ruining editorial timing for human editors.
- Unlit grey Blender `WORKBENCH` clay renders blur into unreadable mud in night scenes.
- Music generators reject prompts containing real film composer names.

<p align="center">
  <img src="assets/aigc-problems.svg" alt="6 Fatal AIGC Filmmaking Failures and v3.1 Engineering Fixes" width="100%" />
</p>

**v3.2 replaces wishful prompting with deterministic studio architecture, Dual-Format Character Asset Cards, `@MAP_*` + `@ROUTE_*` spatial/blocking locks, and automated Python verification.**

---

## 2. v3.2 Architecture & Key Innovations

<p align="center">
  <img src="assets/pipeline.svg" alt="v3.1 Chief Director + 10 Single-File Crafts Architecture" width="100%" />
</p>

### 1. Front-Office `chief-director` + 10-Volume Hollywood Knowledge Base (`references/01..10.md`)
- **Single Unified User Interface & Broad Single-Step Triggers**: You talk only to `chief-director` (or invoke any craft directly)—broadly triggered for full end-to-end AIGC films OR any single pipeline step (novel/story writing, script doctoring, storyboard edits, asset/route design, prompt crafting, acting, scoring, Blender previs, infinite canvas wiring, or post editing). Behind the scenes `chief-director` dispatches Skills `00`–`09`, translates literary scripts into visual grammar, arbitrates cross-craft conflicts, and catches missing beats.
- **Mandatory KB Evidence Lock**: `chief-director` mounts a 10-volume DGA/Hollywood production compendium covering development, production design, acting rescue, cinematography/blocking, global genre formulas, VFX/previs, editing/Chion sound, 20-point QC, AIGC defect triage, and gate templates. Before ruling on any gate (`G0–G8`), it must `read_file` the relevant volume and cite it.
- **Persona Isolation Firewall**: In chat, the Chief Director speaks like a sharp, candid Hollywood soundstage veteran with lively studio banter — but a strict isolation firewall keeps 100% of slang out of `.docx`, `.xlsx`, video prompts, and MCP commands.

### 2. Anti-Skip Single-File Full-Strength Architecture (`00`–`09`)
- End-to-end post-mortems proved that splitting execution skills across dozens of `references/` sub-files caused models to skip up to 75% of craft rules under context pressure (see [ARCHITECTURE-UPGRADE-v3.md](ARCHITECTURE-UPGRADE-v3.md)).
- In v3.1, **every execution Skill (`00`–`09`) has ZERO `references/` subfolders**. All formulas (`D1–D16`, `E1–E18`, 22 auteurs, 15 bad-acting patterns, 6+1 diagonal FOV optical stacks, 24 continuity diagnostics, 11-question Spotting SOP, 43 Editroom schemas, and LibTV Infinite Canvas topology specs) are inlined into each Skill's single `SKILL.md`.

### 3. Clean 2-File Delivery, `@MAP_*` + `@ROUTE_*` Spatial Control & 8-Sheet Master Workbook
<p align="center">
  <img src="assets/master-workbook.svg" alt="Strict 2-File Delivery and 8-Sheet 35-Column Master Workbook" width="100%" />
</p>

- No more cluttered folders full of `.json`, `.txt`, and fragment `.md` files. Every project delivers strictly **2 master files**:
  1. `{Project}_Screenplay.docx` (Hollywood `Courier New` / Chinese `Songti SC`, 1 page ≈ 1 minute)
  2. `{Project}_AI_Production_Master.xlsx` (**8 Sheets, 35 Columns on Sheet 1** uniting shot breakdown, `Incoming/Outgoing` continuity locks, **`@MAP_*` top-down floorplans + `@ROUTE_*` per-scene protagonist blocking & prop interaction route maps** + multi-state I2I asset prompts on Sheets 2–5, acting masters & locked voices, uncapped full-detail Seedance 2.5 video prompts citing `@MAP_*` and `@ROUTE_*` right beside each shot, human post-edit seams, safe instrumental Score Brief, and `F/E` coverage audit).
- **Standalone On-Demand `PROJECT-MEMO.md`**: Only created if the user explicitly requests decision tracking — never embedded inside `.xlsx`, avoiding repetitive Excel read/write token bloat.

### 4. Flexible `4–30s` Sequences & `20–30s` Hero One-Takes + On-Demand Lit Blender EEVEE
<p align="center">
  <img src="assets/blender-v2v.svg" alt="On-Demand Color-Coded Lit Blender EEVEE to Seedance 2.5 V2V Pipeline" width="100%" />
</p>

- **`4–30s` Elastic Segment Planning**:
  - `4–10s`: Focused single shots and protected `E001…` atmospheric/breathing empty shots;
  - `8–20s`: **Fluent Multi-Shot Sequences** chaining connected action or reaction beats with clean internal hard cuts to boost generation efficiency;
  - `15–30s` (especially `20–30s`): **Signature One-Takes** — **FPV Drone Spatial Fly-Throughs** and **Seamless Steadicam Scene Transitions** — strongly paired with on-demand `07` Blender EEVEE previs.
- **Color-Coded Lit `BLENDER_EEVEE_NEXT` (Never Unlit Grey `WORKBENCH`)**: Requires 1+ scene reference image, 1–2 cinema camera references, semantic high-contrast hex materials, and motivated key/rim lights. Once rendered, `chief-director` must visually inspect extracted keyframes via `read_file` before locking the 4-piece V2V kit into Sheet 1.

### 5. Pure Raw Footage Iron Law (Zero Baked Transitions)
- AI video generators must output **100% pure live-camera raw footage from Frame 1 to the final frame** — strictly banning fade in, fade out, cross-dissolve, dip to black, or soft black dissolves inside video prompts.
- All transitions, dissolves, flash cuts, and speed ramps stay under **human editorial judgment** in post-production (`Sheet 6` / `08-editor-editroom`). Both `validate_master_xlsx.py` and `validate_video_prompt.py` mask explicit negative guardrails (avoiding false positives) and hard-fail any baked transition directives.

### 6. Human-in-the-Loop `G0–G8` Gates, On-Demand Infinite Canvas (`09`) & 17 Python Scripts
<p align="center">
  <img src="assets/workflow.svg" alt="G0-G8 Human-in-the-Loop Gates and Python Validators" width="100%" />
</p>

- **Hard Gate Stops (`G0–G8`)**: Agents cannot barrel through downstream stages without user approval at Gate 1 (Screenplay), Gate 2 (Storyboard + Empty-Shot Coverage + Blender Shot Selection), Gate 3 (`@MAP_*` Floorplans + `@ROUTE_*` Blocking Route Maps + Multi-State Assets + Acting + Score), and Gate 4 (Final Workbook).
- **On-Demand Infinite Canvas Auto-Build (`09-canvas-orchestrator`)**: Right after Gate 4, `chief-director` asks whether to auto-deploy to LibTV Desktop (via MCP) or another MCP/CLI canvas—compiling a 1:1 zero-overlap node graph with `@MAP_* -> @ROUTE_*` I2I chains, multi-state asset wiring, and video reference links.
- **Post-Generation On-Demand Editroom (`08`)**: After you render your AI clips, `chief-director` asks whether you want to cut manually in your NLE or automate fine cutting, color matching, 4-track mixing, silence cuts, and `-14/-16/-23 LUFS` export via **Editroom MCP** (strictly verified against all **43 real MCP schemas** — zero hallucinated parameters like `pan=` or `output_path=`).

---

### 7. Dual-Format Character Asset Card Paradigm (`v3.2` — Legacy 3-View Turnarounds Abolished)
- **Strict Visual Lock**: All character asset cards and multi-state variants lock a **solid seamless neutral mid-gray studio backdrop** (`~#888888`) and **professional studio portrait lighting** (**soft diffused facial key/fill light + crisp, sharp rim/contour light**).
- **Mandatory Gate 3 User Format Inquiry**: Users choose between:
  - **`16:9 Horizontal 6-Grid`** (`3×2`: Front/Side/Back tight head close-ups + Front/Side/Back headless full body) — *captures more angles and full 360° coverage*;
  - **`9:16 Vertical 4-Grid`** (`2×2`: Top-Left Front Head, Top-Right Side Head, Bottom-Left Front Headless Body, Bottom-Right Back Headless Body) — *larger character area per panel for sharper facial & wardrobe detail*.
- **Full Pipeline & Canvas Integration**: Bundled white-model framing assets (`assets/framing/`) + 4 deterministic scripts in `03-lira-image` (`prepare_card_request.py`, `check_card_request.py`, `compose_character_card.py`, `verify_native_pixels.py` for bit-exact lossless composition), **13-column Sheet 2** (`Character Card Layout`), and `09-canvas-orchestrator` **`card` & `atomic`** modes.

---

## 3. Meet the 11-Skill Crew

Available in both **[English (`en/skills/`)](en/skills)** and **[Chinese (`zh/skills/`)](zh/skills)**:

| Skill | Role | Core Outputs & Key Guarantees |
|---|---|---|
| [`chief-director`](en/skills/chief-director/SKILL.md) | **Front-Office Director & Gatekeeper** | Unified user entry (broad full-pipeline or single-step triggers), `Vol.01–10` KB evidence lock, `G0–G8` stops, `E001…` & `@MAP_*`/`@ROUTE_*` protection, Blender visual frame QA |
| [`00-cinema-pipeline`](en/skills/00-cinema-pipeline/SKILL.md) | **Back-Office Showrunner & QA Engine** | `@TAG` registry, 6-dim continuity spec, unrestricted prompt detail floors, `@MAP_*`/`@ROUTE_*` validation, raw-footage linter |
| [`01-screenplay`](en/skills/01-screenplay/SKILL.md) | **Hollywood Screenwriter** | Novel/story/script writing & doctoring, 7 narrative mentors, Save the Cat! 15 beats, 6-layer anti-plot-hole audit, `export_screenplay_docx.py` |
| [`02-pony-cinecut-plan`](en/skills/02-pony-cinecut-plan/SKILL.md) | **Editorial Breakdown & Workbook Architect** | `D1–D16`, `E1–E18`, 22 auteurs, Murch's Rule of Six, `4–30s` segments, `@MAP_*` & `@ROUTE_*` registration, `generate_master_xlsx.py` |
| [`03-lira-image`](en/skills/03-lira-image/SKILL.md) | **Production Designer & T2I Specialist** | Dual-Format Character Asset Cards (`16:9 6-Grid` / `9:16 4-Grid` · gray backdrop + soft facial & crisp rim light + lossless pixel scripts), `@MAP_*` & `@ROUTE_*`, multi-state I2I |
| [`04-acting-system`](en/skills/04-acting-system/SKILL.md) | **Performance & Voice Director** | Behavior-under-pressure, 6 Eye-Life laws, 15 bad-acting anti-patterns, Sheet 2 Master/Voice & Sheet 1 beats |
| [`05-cinedance-director`](en/skills/05-cinedance-director/SKILL.md) | **AI Video Execution Director** | Uncapped 12-section Seedance 2.5 prompts, 6+1 diagonal FOV stacks, 24 diagnostics, `@MAP_*` & `@ROUTE_*` locks, pure raw footage & V2V sync |
| [`06-cine-score-composer`](en/skills/06-cine-score-composer/SKILL.md) | **Film Composer & Soundscape Architect** | 3-round 11-question Spotting SOP (Q1 Anti-Ref), 11-composer safe table, Silence Spots, instrumental Suno/Udio |
| [`07-cinematographer-blender`](en/skills/07-cinematographer-blender/SKILL.md) | **DP & On-Demand Blender EEVEE Architect** | 3-layer depth, `15–30s` FPV drone & Steadicam oners, lit color-coded EEVEE previs, 5-step visual QA loop |
| [`08-editor-editroom`](en/skills/08-editor-editroom/SKILL.md) | **Supervising Editor & Editroom MCP** | Post-generation on-demand cut, macOS install guide, exact 43 Editroom MCP schemas, `-14/-16/-23 LUFS` export |
| [`09-canvas-orchestrator`](en/skills/09-canvas-orchestrator/SKILL.md) | **AI Platform & Infinite Canvas Engineer** | On-demand LibTV Desktop MCP / extensible canvas 1:1 zero-overlap build, `card` & `atomic` character card modes, `@MAP_* -> @ROUTE_*` & I2I wiring |

---

## 4. Quick Start & Complete Usage Guide

### Step 1 · Clone & Load Into Your AI Coding Agent

```bash
git clone https://github.com/Zq1641/ai-cinema-pipeline.git
cd ai-cinema-pipeline
```

Copy either `en/skills/*` (for English deliverables) or `zh/skills/*` (for Chinese deliverables) into your agent's skills/plugins directory (e.g., Antigravity, Claude Code `.claude/skills/`, Cursor, or Codex), or open the repo directly as a workspace.

> **Python dependency check** (needed when running the 17 validation/composition/export scripts):
> ```bash
> pip install python-docx openpyxl pillow
> ```

### Step 2 · Run the Director-Led Workflow (`G0` → `G8`)

Kick off a new conversation by talking directly to `chief-director`:

> *"Call `chief-director`: I want to direct a 45-second noir sci-fi short film about a courier holding an unbreakable glass vial in a rain-swept metro station. Let's align G0 and draft the screenplay."*

1. **Gate 0–1 (Tone & Screenplay)**: Answer 2–4 concise alignment questions -> review `{Project}_Screenplay.docx` -> confirm **Gate 1**.
2. **Gate 2 (`4–30s` Storyboard & Empty-Shot Lock)**: Review the 8-Sheet workbook skeleton (`S01..SXX`, `4–10s` single/empty shots, `8–20s` fluent multi-shot sequences, `15–30s` signature one-takes) and pick which hero shots warrant **on-demand Blender EEVEE previs** -> confirm **Gate 2**.
3. **Gate 3 (Character Asset Cards, Parallel Stills, Acting & Score)**: Choose **`16:9 6-Grid`** or **`9:16 4-Grid`**, then generate Character Asset Cards (via atomic lossless composition or direct card T2I), locations, and props using **Sheets 2–5** (Seedream 5.5 / Nano Banana Pro / Midjourney) -> confirm **Gate 3**.
4. **Gate 4 (Optional Blender V2V + Pure Raw Seedance Prompts)**:
   - For on-demand Blender hero shots: approve the reference + film comp + lit EEVEE prompt -> inspect the extracted frames with `chief-director` -> lock the 4-piece V2V kit (`previs_SXX.mp4` + V2V prompt + `@TAG` stills + optional audio).
   - Run the final master workbook validator (`0` errors) and generate your raw clips on Seedance 2.5 (or your chosen model).
5. **Gate 5–8 (Post-Generation Editroom or Manual NLE)**: Once your clips are rendered, tell `chief-director` whether you want to edit manually using `Sheet 6` or automate cutting, color matching, 4-track Foley/dialogue mixing, and LUFS export via **Editroom MCP**.

### Step 3 · Run the Deterministic Validators Yourself (CLI)

From inside `en/skills/` (or `zh/skills/`):

```bash
# 1. Export Hollywood-formatted screenplay (.docx)
python3 01-screenplay/scripts/export_screenplay_docx.py \
  --input /tmp/script.md --output ./Rainy_Station_Screenplay.docx --lang en

# 2. Build the unified 8-Sheet Master Workbook (.xlsx)
python3 02-pony-cinecut-plan/scripts/generate_master_xlsx.py \
  --input /tmp/master_plan.json --output ./Rainy_Station_AI_Production_Master.xlsx

# 3. Full Master Gate Check (4-30s pacing, DROPPED_PROP, E001 coverage, @MAP_*/@ROUTE_*, zero baked fades, zero Higgsfield)
python3 00-cinema-pipeline/scripts/validate_master_xlsx.py \
  ./Rainy_Station_AI_Production_Master.xlsx --target-duration 45.0 --stage g4

# 4. Individual Prompt, Previs, Score, Editroom & Infinite Canvas Audits
python3 05-cinedance-director/scripts/validate_video_prompt.py --platform seedance2.5 --lang en --file /tmp/s03_prompt.txt --previs /tmp/previs_S03.json
python3 06-cine-score-composer/scripts/validate_score_brief.py /tmp/score_brief.json --platform suno --lang en
python3 07-cinematographer-blender/scripts/validate_previs_spec.py /tmp/previs_S03.json --ledger /tmp/ledger.json
python3 08-editor-editroom/scripts/validate_edit_plan.py /tmp/edit_plan.json --prompt /tmp/edit_prompt.txt
python3 09-canvas-orchestrator/scripts/build_canvas_plan.py ./Rainy_Station_AI_Production_Master.xlsx --output /tmp/canvas_plan.json && \
  python3 09-canvas-orchestrator/scripts/validate_canvas_plan.py /tmp/canvas_plan.json --xlsx ./Rainy_Station_AI_Production_Master.xlsx
```

---

## 5. 2026 Platform Routing & Unrestricted Detail Floors

<p align="center">
  <img src="assets/models-routing.svg" alt="2026 Multi-Platform Model Routing and Detail Baselines" width="100%" />
</p>

| Domain | Recommended Platforms | EN Detail Floor (`--lang en`, Unlimited Max) | ZH Detail Floor (`--lang zh`, Unlimited Max) | Enforcement |
|---|---|---|---|---|
| **Primary Video** | **Seedance 2.5** *(Default)* | `≥ 1,500` chars (unlimited max) | `≥ 900` chars (unlimited max) | 12-Section Sealed + `@MAP_*`/`@ROUTE_*` + Zero Baked Fades |
| **Alternative Video** | **MAGI-2** / **Kling 4.0** / **MiniMax H3** / **Veo 3.1** / **Sora 2** / **Runway 4.5** | Scaled floor (`300–1,500`, unlimited) | Scaled floor (`150–900`, unlimited) | Checked by `check_prompt_budget.py` |
| **Photoreal / Precision Stills** | **Seedream 5.5** / **Nano Banana Pro (NB2)** | `≥ 450` chars (unlimited max) | `≥ 250` chars (unlimited max) | `16:9 6-Grid / 9:16 4-Grid` Cards + `@MAP_*` + `@ROUTE_*` |
| **Stylized / Concept Stills** | **Midjourney** *(+ GPT Image 2.6 / FLUX.2 assist)* | `≥ 350` chars (unlimited max) | `≥ 200` chars (unlimited max) | Written directly into Master Sheets 2–5 |
| **Acting & Voice (`04`)** | Master / Per-Shot / Locked Voice | `≥ 650` / `≥ 280` / `≥ 100` | `≥ 220` / `≥ 90` / `≥ 35` | Auditable physical micro-behavior only |
| **Score & Foley (`06`)** | **Suno v4.5/v5/v5.5** / **Udio v1.5/v2** | `≥ 180` chars (unlimited max) | `≥ 90` chars (unlimited max) | Instrumental lock + Zero real composers |

---

## 6. Repository Structure

```text
ai-cinema-pipeline/
├── README.md                        # English GitHub Homepage (this page)
├── README_ZH.md                     # 🇨🇳 Chinese Homepage Entry
├── install.sh                       # ⚡ 30-second one-line installer (EN/ZH, Claude/Cursor/Antigravity/Codex)
├── docs/                            # 🎬 Interactive GitHub Pages Tutorial & G0-G8 Explorer
├── examples/                        # 📦 Runnable Starter Showcase (verified .docx + .xlsx, Errors=0)
├── ARCHITECTURE-UPGRADE-v3.md       # v2 -> v3.2 Post-Mortem & Architecture Upgrade Report
├── assets/                          # SVG Architecture Diagrams & Social Preview
├── en/                              # Full English Edition (README, SYSTEM-INTRO, 11 Skills, 10-Vol KB, 17 .py Scripts, Framing Assets)
├── zh/                              # Full Chinese Edition (README, SYSTEM-INTRO, 11 Skills, 10-Vol KB, 17 .py Scripts, Framing Assets)
├── LICENSE · NOTICE.md · CONTRIBUTING.md · SECURITY.md · .claude-plugin/ · .github/
```

---

## 7. Attribution & License

- **Attribution & Lineage**: Original foundational methodologies of **`LIRA`** (`03-lira-image`), **`ACTING`** (`04-acting-system`), and **`CINEDANCE`** (`05-cinedance-director`) originate from [Higgsfield AI](https://higgsfield.ai), while the v3.2 atomic single-view validation & lossless native-pixel composition pattern draws inspiration from [`character-asset-card`](https://github.com/GaryLauLGY/character-asset-card). All downstream user-facing platform routing and deliverables have been modernized to **Seedance 2.5**, **Seedream 5.5**, **Nano Banana Pro**, and **Midjourney** with zero proprietary product lock-in.
- **Original System Architecture**: **`chief-director`**, the 10-Volume Hollywood Knowledge Base, **`00-cinema-pipeline`**, **`01-screenplay`**, **`02-pony-cinecut-plan`**, **`06-cine-score-composer`**, **`07-cinematographer-blender`**, **`08-editor-editroom`**, **`09-canvas-orchestrator`**, the unified 8-Sheet Master Workbook, and all 17 deterministic Python scripts are authored by **Pony (PONY ATELIER)**.
- **Optional MCP Integrations**: Designed to pair cleanly with `blenderwright` MCP (Blender EEVEE previs), `libtv` MCP / extensible infinite canvas tools (`09-canvas-orchestrator`), and [Editroom](https://github.com/robbietilton/Editroom) MCP (macOS AI NLE).
- Licensed under the [MIT License](LICENSE) (see [NOTICE.md](NOTICE.md) for third-party methodology attributions).
- Questions, showcase reels, or workflow ideas? Join **[GitHub Discussions](https://github.com/Zq1641/ai-cinema-pipeline/discussions)**! If this pipeline helped you ship a better AI film, please leave a **⭐ Star**!

<details>
<summary>📈 Star History</summary>

[![Star History Chart](https://api.star-history.com/svg?repos=Zq1641/ai-cinema-pipeline&type=Date)](https://star-history.com/#Zq1641/ai-cinema-pipeline&Date)

</details>
