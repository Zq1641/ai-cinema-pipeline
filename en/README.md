# PONY ATELIER · AI Cinema Pipeline (v3.2 English Master-Workbook Production System)

> One central front-office lead (`chief-director`) orchestrating 10 single-file, full-featured execution Skills (`00`–`09`), delivering end-to-end AI cinema production through **`1 Professional Screenplay .docx + 1 All-in-One 8-Sheet Master Workbook .xlsx`**, plus optional 1:1 Infinite Canvas orchestration (LibTV Desktop MCP, etc.) ([System Philosophy & Iron Laws](SYSTEM-INTRO.md) · [v3.1 Architecture Upgrade](../ARCHITECTURE-UPGRADE-v3.md)).

---

## End-to-End Collaboration Workflow

```mermaid
flowchart TD
    U(["Director / User Creative Brief"]) --> CD["chief-director Front-Office Hub<br/>Mandatory 10-Vol Local KB · Set-Veteran Banter · G0-G8 Gates"]
    CD -->|"G1: Script Lock"| S01["01-screenplay<br/>Hollywood Standard Screenplay .docx"]
    CD -->|"G2: 4-30s Flexible Cuts & Env Shot E001 Protection"| S02["02-pony-cinecut-plan<br/>8-Sheet Master (8-20s Shot Groups / 20-30s One-Take)"]
    CD -->|"G3: Character Cards (16:9 6-Grid/9:16 4-Grid), Floorplans & Routes"| S03["03-lira-image & 04-acting-system<br/>Seedream 5.5 / NBP / Midjourney Asset Prompts<br/>Sheet 2-5 (Character Cards, @MAP_* & @ROUTE_*) + Acting & Voice Lock"]
    CD -->|"15-30s FPV/Steadicam Money-Shot Trigger"| S07["07-cinematographer-blender<br/>Color-Coded Lit EEVEE Previs Render .mp4"]
    S07 -->|"Chief Director read_file Frame-by-Frame Visual QA"| CD
    CD -->|"G4: Pure Raw Video & Score Written to Master"| S05["05-cinedance-director & 06-cine-score-composer<br/>Sheet 1 Clean Seedance 2.5 Prompts (@MAP_*/@ROUTE_*) + Sheet 7"]
    S05 -->|"Optional On-Demand Infinite Canvas Sync"| S09["09-canvas-orchestrator<br/>LibTV Desktop MCP/CLI 1:1 Zero-Overlap Nodes + Prompts + Route/I2I Wiring"]
    S09 -->|"After User Generates All A/V Footage"| ASK{"Run Editroom Auto-Cut?"}
    ASK -->|"No"| DONE(["Clean Two-File Wrap"])
    ASK -->|"Yes"| S08["08-editor-editroom<br/>43-Tool Validation + macOS Setup / MCP Conform & Export"]
```

---

## Deliverable Iron Laws (Minimalist Zero-Redundancy)

By default, the project directory outputs **ONLY 2 files**:
1. **`{Project}_Screenplay.docx`**: Industry-standard formatted screenplay exported via [export_screenplay_docx.py](skills/01-screenplay/scripts/export_screenplay_docx.py).
2. **`{Project}_AI_Production_Master.xlsx`**: **8-Sheet, 35-column all-in-one production workbook** generated via [generate_master_xlsx.py](skills/02-pony-cinecut-plan/scripts/generate_master_xlsx.py):
   - **`Sheet1_Shot_Plan_And_Prompts`**: 35 columns, including timecodes, `Incoming / Outgoing` continuity states, `F/E` shot-type classification, per-shot acting direction, ready-to-run Seedance 2.5 video prompts, and on-demand Blender previs control prompts
   - **`Sheet2_Characters_And_T2I`**: 13 columns, featuring the Dual-Format Character Asset Card layout (`16:9 6-Grid` / `9:16 4-Grid`), fixed neutral mid-gray backdrop + studio soft facial & crisp rim lighting T2I prompts, master acting profiles, and locked voice prompts
   - **`Sheet3_Locations_And_T2I`**: Vertical top-down floorplans (`@MAP_*`), per-scene protagonist blocking route maps (`@ROUTE_*`), and universal multi-angle / lighting-baseline location T2I prompts
   - **`Sheet4_Props_Vehicles_And_T2I`**: Universal prop/vehicle material and wear-evolution T2I prompts
   - **`Sheet5_Brand_Visuals_And_T2I`**: Logo/typography/packaging specs and T2I prompts
   - **`Sheet6_Edit_Seams_And_Rhythm`**: Cross-shot seam matching, action/eyeline anchors, J/L-cut offsets, and audiovisual continuity audit
   - **`Sheet7_Score_And_Audio_Prompts`**: Silence spots, Foley stems, anti-references, and composer-name-free safe Suno/Udio prompts
   - **`Sheet8_Script_Coverage_Audit`**: Item-by-item audit verifying 100% placement of every narrative beat (`F`) and atmospheric/environmental shot (`E`)
3. **Optional Project Memo**: Only when explicitly requested by the user, generate a standalone `PROJECT-MEMO.md`; NEVER embed the memo inside the `.xlsx` workbook.

---

## Complete Skill Panorama (Single-File Full-Payload Architecture)

| Module | Directory & Core File | Core Responsibilities | Companion Deterministic Scripts |
|---|---|---|---|
| **Chief Director** | [chief-director](skills/chief-director/SKILL.md) | Sole user dialogue hub, G0–G8 gatekeeping, mandatory 10-volume KB (`references/`) retrieval, Blender frame QA, pitfall radar | 10-volume KB retrieval protocol |
| **00 Pipeline Ops** | [00-cinema-pipeline](skills/00-cinema-pipeline/SKILL.md) | Stage state validation, prompt detail floor (unlimited length), zero-leak scanning, workbook & continuity validation | [check_prompt_budget.py](skills/00-cinema-pipeline/scripts/check_prompt_budget.py) / [validate_master_xlsx.py](skills/00-cinema-pipeline/scripts/validate_master_xlsx.py) / [validate_continuity.py](skills/00-cinema-pipeline/scripts/validate_continuity.py) |
| **01 Screenplay** | [01-screenplay](skills/01-screenplay/SKILL.md) | 7-mentor narrative engine, 6-layer anti-plot-hole audit, professional `.docx` screenplay export | [export_screenplay_docx.py](skills/01-screenplay/scripts/export_screenplay_docx.py) |
| **02 Cinecut Plan** | [02-pony-cinecut-plan](skills/02-pony-cinecut-plan/SKILL.md) | D1–D16 / E1–E18 formulas, `E001` environmental shot protection, 8-Sheet 35-col master workbook generation & QA | [generate_master_xlsx.py](skills/02-pony-cinecut-plan/scripts/generate_master_xlsx.py) / [generate_cinecut_xlsx.py](skills/02-pony-cinecut-plan/scripts/generate_cinecut_xlsx.py) / [validate_cinecut_xlsx.py](skills/02-pony-cinecut-plan/scripts/validate_cinecut_xlsx.py) |
| **03 Image Assets** | [03-lira-image](skills/03-lira-image/SKILL.md) | Dual-format Character Asset Cards (`16:9 6-Grid` / `9:16 4-Grid` · solid gray + soft key & rim light), `@MAP_*` floorplans & `@ROUTE_*` route maps | [prepare_card_request.py](skills/03-lira-image/scripts/prepare_card_request.py) / [check_card_request.py](skills/03-lira-image/scripts/check_card_request.py) / [compose_character_card.py](skills/03-lira-image/scripts/compose_character_card.py) / [verify_native_pixels.py](skills/03-lira-image/scripts/verify_native_pixels.py) |
| **04 Acting System** | [04-acting-system](skills/04-acting-system/SKILL.md) | Observable micro-actions under pressure, unlimited locked voice prompts, dialogue emotional curves | Synced to Sheet 1 & Sheet 2 |
| **05 Video Prompts** | [05-cinedance-director](skills/05-cinedance-director/SKILL.md) | 4-D & full 10–12 section prompt assembly (Seedance 2.5 primary, unlimited chars, incl. `@MAP_*`, `@ROUTE_*` & Blender V2V lock) | [validate_video_prompt.py](skills/05-cinedance-director/scripts/validate_video_prompt.py) |
| **06 Score & Foley** | [06-cine-score-composer](skills/06-cine-score-composer/SKILL.md) | 3-round 11-question Spotting Session, 11-composer safe acoustic translation matrix, copyright-safe instrumental prompts | [validate_score_brief.py](skills/06-cine-score-composer/scripts/validate_score_brief.py) |
| **07 Previs & Optics** | [07-cinematographer-blender](skills/07-cinematographer-blender/SKILL.md) | On-demand money-shot blocking & **color-coded lit `BLENDER_EEVEE`** camera previs (ref images + frame QA required) | [validate_previs_spec.py](skills/07-cinematographer-blender/scripts/validate_previs_spec.py) |
| **08 Editroom Cut** | [08-editor-editroom](skills/08-editor-editroom/SKILL.md) | Post-generation on-demand trigger: Murch editing rhythm, macOS setup guide & 43-tool Editroom MCP execution | [validate_edit_plan.py](skills/08-editor-editroom/scripts/validate_edit_plan.py) |
| **09 Canvas Build** | [09-canvas-orchestrator](skills/09-canvas-orchestrator/SKILL.md) | On-demand LibTV Desktop MCP / infinite canvas auto-connect: 1:1 non-overlapping zones, prompts (incl. 16:9/9:16 cards & atomic mode) & `@MAP_*`/`@ROUTE_*`/I2I wiring | [build_canvas_plan.py](skills/09-canvas-orchestrator/scripts/build_canvas_plan.py) / [validate_canvas_plan.py](skills/09-canvas-orchestrator/scripts/validate_canvas_plan.py) |

---

## Original Attribution

The image generation, character acting, and cinematographic blocking vocabulary in this pipeline draws inspiration from and pays tribute to the original methodology of **Higgsfield AI**, fully refactored for industrial English production and adapted to current platforms by PONY ATELIER. All creator-facing deliverables and prompt texts have been completely scrubbed of legacy platform identifiers.
