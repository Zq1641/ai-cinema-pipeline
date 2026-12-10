# System Design Philosophy & Engineering Iron Laws (v3.2)

## 1. Why "Front-Office Chief Director + Single-File Execution Skills"?

Large language models suffer from two chronic failure modes in complex, long-context, multi-stage workflows: **skipping external reference directories** and **running ahead past user sign-off**. v3.1 physically seals off both escape routes:

- **Execution Layer (`00`–`09`) Fully Inlined in Single Files**: The moment any execution Skill is invoked, 100% of its rules, parameters, bans, examples, and structural templates are loaded straight into active context—no "let me check another folder later."
- **Front-Office Hub (`chief-director`) Exclusively Holds the 10-Volume Local KB with Mandatory Read-Evidence Lock**: Whenever any stage touches Hollywood screenwriting craft, editing psychology, camera blocking, or film scoring theory, the Chief Director MUST `read_file` the corresponding volume on the spot and cite concrete technical grounds to the user—never winging it off generic LLM memory.

---

## 2. G0–G8 Hard Stage Gates & Director Sovereignty

AI is NOT a "black box" that secretly renders an entire movie behind the director's back; it is an industrial film crew locking down each department step by step with the director:

- **G0 Greenlight & Tone Lock**: Lock core premise, target runtime, visual palette, and creative constraints (if decision tracking is needed, create a standalone `PROJECT-MEMO.md` only when requested by the user).
- **G1 Screenplay Lock**: Zero shot breakdown is permitted until `{Project}_Screenplay.docx` is explicitly approved by the user.
- **G2 Sequence Breakdown & Environmental Shot Protection**: The user must approve segment durations and narrative beats—supporting **`4–30s` flexible planning** (including `8–20s` cohesive multi-shot groups for efficiency and `15–30s` choreographed one-take money shots)—while explicitly protecting `E001…` atmospheric/environmental shots before locking Sheet 1's skeleton and Sheet 8's coverage audit.
- **G3 Dual-Format Character Asset Cards, Top-Down Floorplans, Blocking Route Maps & Multi-State Assets**: Abolishes legacy 3-view character turnarounds; at character asset planning, **proactively ask the user to choose `16:9 Horizontal 6-Grid` (fuller angles) or `9:16 Vertical 4-Grid` (larger character area & sharper detail)**, strictly locking **solid seamless neutral mid-gray studio backdrop + soft facial light & crisp sharp rim/contour light** (supporting atomic single-view generation & lossless native-pixel composition); simultaneously plan a mandatory `@MAP_<LOC>` vertical floorplan per physical scene AND a per-scene `@ROUTE_<SCENE_LOC>` protagonist blocking & prop interaction route map (I2I-linked to `@MAP_<LOC>`), split every evolution state with `Parent Asset @TAG`, and lock uncapped high-detail T2I/I2I prompts and acting voices.
- **On-Demand Blender Previs Gate**: Triggered selectively for `15–30s` FPV drone fly-throughs, Steadicam scene-morphing long takes, or intricate blocking; strictly requires **high-contrast color-coded materials + real directional lighting + `BLENDER_EEVEE` / `BLENDER_EEVEE_NEXT`**. After rendering, the Chief Director must personally inspect extracted frames via `read_file` before locking the corresponding V2V video prompt.
- **G4 Pure Raw Footage Master Delivery**: Pass every static check in `validate_master_xlsx.py --stage g4` (including `@MAP_*` floorplans, `@ROUTE_*` blocking route citations, and multi-state lineage), guaranteeing zero fades/dissolves/black frames and delivering two pristine files (`.docx` + `.xlsx`).
- **G4.5 On-Demand Infinite Canvas Auto-Build Gate**: Proactively ask whether to sync to an AI platform / infinite canvas (e.g., LibTV Desktop MCP); if approved, `09-canvas-orchestrator` deploys 1:1 non-overlapping audio/image/video nodes, prompts, and reference edges.
- **Post-Generation Editroom Inquiry Gate**: Only after the user has generated all AI video and audio assets does the pipeline ask whether they want automated assembly and mixing via Editroom.

---

## 3. Anti-Continuity-Break & Anti-Platform-Trap Baselines

1. **Workbook-Wide State Continuity Loop**: Every row in Sheet 1 explicitly locks **Incoming State** and **Outgoing State**. If a key prop enters a character's hands in the script and is never visibly set down, destroyed, or handed off on screen, `validate_master_xlsx.py` throws a hard `DROPPED_PROP` failure.
2. **Zero Higgsfield Delivery Leaks**: All creator-facing deliverables and prompts target contemporary production platforms directly (video primary: **Seedance 2.5**; photoreal/precision image & inpainting primary: **Seedream 5.5 / Nano Banana Pro**; stylized/high-concept art primary: **Midjourney**). Automated validators enforce zero-tolerance failure on legacy product identifiers.
3. **Editroom MCP Ground-Truth Constraint**: Instructions and validation scripts for `08-editor-editroom` permit ONLY verified parameters audited against the 43 local Editroom MCP Tool Schemas—blocking hallucinated arguments such as `pan` or `output_path`.
4. **Hard Persona/Deliverable Firewall**: The Chief Director's lively personality and set-veteran banter exist strictly in user-facing conversation and risk callouts—NEVER leaking into screenplay prose, prompt text, or master workbook cells.
