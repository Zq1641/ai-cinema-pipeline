# PONY ATELIER · AI Cinema Pipeline · Skill System Documentation (README)

> An end-to-end AI film production system that takes you from "a one-line spark of inspiration" to "an editable cut + a generatable score."
> Composed of six Skills working in concert: **screenplay (scriptwriting) → PONY cinecut-plan (editing supervisor) → LIRA (art assets) → ACTING (character performance) → CINEDANCE (camera execution) → cine-score-composer (film scoring)**.
> Each Skill has a defined role and a sequential hand-off (or parallel collaboration), collectively turning vague inspiration into a controllable, generatable, deliverable, cinematic AI film product.

---

## 0. Copyright & Attribution Statement

**PONY ATELIER · AI Cinema Pipeline** is designed and maintained by **Pony (system author)**. The system's six Skills follow a **3 + 3 dual-layer architecture**, with copyright and attribution cleanly partitioned as follows:

| Layer | Skill | Origin |
|---|---|---|
| **Core Layer (Higgsfield-original)** | **LIRA SKILL** | Originally developed by [Higgsfield AI](https://higgsfield.ai) |
| | **ACTING SKILL** | Originally developed by Higgsfield AI |
| | **CINEDANCE HIGGSFIELD SKILL** | Originally developed by Higgsfield AI |
| **Extension Layer (Pony-original)** | **screenplay SKILL** | Originally developed by Pony (fills the upstream scriptwriting stage) |
| | **PONY cinecut-plan SKILL** | Originally developed by Pony (fills the midstream editing-segmentation stage) |
| | **cine-score-composer SKILL** | Originally developed by Pony (fills the downstream scoring stage) |

**Core contributions of PONY ATELIER** (independently delivered by Pony):
- The hand-off protocol between the six Skills (@TAG protocol, file-exchange conventions)
- End-to-end pipeline architecture (a six-craft relay workflow)
- Self-check mechanism design (six-layer self-check / nine-item self-check / eleven-question SOP)
- Cross-platform translation conventions (video / image / music multi-platform adaptation)
- Industry methodology codification (Hollywood five-mentor system, Hollywood composer 11-question communication SOP)

The three Higgsfield core Skills were originally developed by the Higgsfield AI team; this system is licensed to integrate, extend, and commercially use them. Any reference, commercial use, or redistribution of the three Higgsfield Skills must comply with Higgsfield AI's own licensing terms.

---

## Contents

- [0. Copyright & Attribution Statement](#0-copyright--attribution-statement)
- [1. System Overview](#1-system-overview)
- [2. Pipeline Architecture Diagram](#2-pipeline-architecture-diagram)
- [3. The Six Skills in Detail](#3-the-six-skills-in-detail)
  - [① screenplay](#-screenplay--scriptwriting-the-creative-source)
  - [② PONY cinecut-plan](#-pony-cinecut-plan--editing-segmentation-planner-upstream-supervisor)
  - [③ LIRA](#-lira--image-generation-and-routing-expert-art-asset-line)
  - [④ ACTING](#-acting--character-performance-system-soul-injection)
  - [⑤ CINEDANCE](#-cinedance--video-prompt-director-final-execution)
  - [⑥ cine-score-composer](#-cine-score-composer--film-scoring-audio-line)
- [4. Full Workflow](#4-full-workflow)
- [5. Skill Collaboration & Data Flow](#5-skill-collaboration--data-flow)
- [6. Quick-Reference Matrix](#6-quick-reference-matrix)
- [7. Usage Notes & Common Pitfalls](#7-usage-notes--common-pitfalls)
- [8. Real Example: A 15-Second Brand Spot](#8-real-example-a-15-second-brand-spot)
- [9. File Manifest](#9-file-manifest)

---

## 1. System Overview

These six Skills are not a row of parallel independent tools — they are an **industrial pipeline with strict sequencing and mutual data hand-offs**, covering the entire path from creative inspiration, script, through to finished cut + score.

| Order | Skill | Role Metaphor | One-Line Position |
|:--:|---|---|---|
| ① | **screenplay** | Script consultant + structural engineer | From a one-line spark / outline / source work, deliver a Hollywood-grade Word screenplay |
| ② | **PONY cinecut-plan** | Editing director + production supervisor | Translate the script into a "segment battle-plan" that an editor can stitch together and an AI can generate from |
| ③ | **LIRA** | Art director + casting director | Generate and manage all static visual assets (characters / scenes / props / retouching) |
| ④ | **ACTING** | Performance director | Bring AI video characters "to life," writing observable, truthful performance |
| ⑤ | **CINEDANCE** | Director | Assemble assets + performance + story into the final generatable video camera prompt |
| ⑥ | **cine-score-composer** | Composer + sound architect | Score communication + script analysis + Suno/Udio AI music prompt generation |

**Target Generation Platforms**
- **Video side**: Seedance 2.5 / Kling / MINIMAX H3
- **Image side**: Higgsfield Soul 2.0, Soul Cinema, AI Cast, Nano Banana Pro (NBP), Seedream 4.5, GPT Image 2
- **Music side**: Suno / Udio

---

## 2. Pipeline Architecture Diagram

```mermaid
flowchart TD
    A["💡 One-line spark<br/>or story outline"] --> B["① screenplay<br/>Scriptwriting"]
    B -->|"Word screenplay<br/>+ Core setting memo"| C["② PONY cinecut-plan<br/>Editing segment planning"]
    C -->|"XLSX segment master<br/>+ @TAG + elaboration"| D["③ LIRA<br/>Art asset generation"]
    C -->|"Segment elaboration"| G["⑤ CINEDANCE<br/>Video prompt director"]
    D -->|"Reference images + Soul ID<br/>@SCENE / @HERO"| G
    F["④ ACTING<br/>Character performance system"] -->|"Performance master profile +<br/>Scene performance paragraphs"| G
    H["⑥ cine-score-composer<br/>Film scoring"] -->|"Suno/Udio prompt<br/>+ Score Brief"| G
    H -->|"Score assets"| K["🎵 Score assembly"]
    G -->|"Per-segment English video prompt"| I["🎬 AI video generation<br/>Seedance 2.5 / Kling / H3"]
    I -->|"Segment assets + cut-points"| J["✂️ Human editor<br/>stitches per PONY cut-points"]
    J --> L["🎞️ Finished cut"]
    K --> L

    style B fill:#e91e63,color:#fff
    style C fill:#4a90d9,color:#fff
    style D fill:#7cb342,color:#fff
    style F fill:#ab47bc,color:#fff
    style G fill:#ef6c00,color:#fff
    style H fill:#ff7043,color:#fff
```

**One-sentence understanding**: screenplay decides "what the story is"; PONY decides "what to shoot and how to cut"; LIRA decides "what it looks like"; ACTING decides "how to perform"; CINEDANCE assembles the three visual threads into camera instructions; cine-score-composer writes generatable cinematic score for the entire cut.

---

## 3. The Six Skills in Detail

### ① screenplay — Scriptwriting (the creative source)

| Item | Description |
|---|---|
| **Position** | A Hollywood-grade script consultant — from a one-line spark / story outline / source work, produces a shootable Word-format screenplay |
| **Input** | Any creative input: one-line spark / story seed / character setup / prose excerpt / existing screenplay / source work (novel / comic / event / game) |
| **Output** | **Final deliverable = Word file (.docx)**, with standard-format screenplay + optional appendices (core setting memo / structural beat sheet / creation self-evaluation / self-check report) |
| **What it does NOT do** | No editing segmentation, no art prompts, no video prompts, no scoring (those are handed off to subsequent Skills) |

**Core methodology — The Five-Mentor System**
- **Robert McKee**: story value and character arc
- **Blake Snyder**: beat sheet and commercial-genre structure ("Save the Cat" 15 beats)
- **Joseph Campbell**: mythological narrative and the Hero's Journey
- **Syd Field**: systematized three-act structure
- **John Truby**: moral argument and the 22-step structure

**Toolbox coverage**
- **10 macro structures**: Three-Act / Hero's Journey / Freytag's Pyramid / Story Circle / Seven-Point Structure / Eight-Sequence / Fichte Curve / York Five-Act / Aristotle's *Poetics* / Qi-Cheng-Zhuan-He (起承转合)
- **Beat tools**: Save the Cat 15-beat sheet
- **Genre taxonomy**: Save the Cat's 10 story genres (Monster in the House / Golden Fleece / Wish Fulfillment, etc.)
- **Character theory**: Character Arc / Want vs. Need / Wound–Trauma–Ghost / Three-Dimensional Character / Villain Principles
- **Scene-construction iron rules**: Every scene has a turning point / the scene is a mini-story / late-in, early-out / setup and payoff
- **Dialogue golden rules**: Subtext / dialogue is action / avoid "on-the-nose" / each character has a unique voice

**Five-stage workflow (cannot be skipped)**
1. **Stage 0 Input recognition**: Identify the input type, select one of five modes (co-create from scratch / structure completion / script revision / derivative adaptation / micro-creation)
2. **Stage 1 Deep diagnosis**: Use WebSearch to supplement background knowledge + 20+ targeted questions (six dimensions: world hard-boundaries / story alchemy / character core / central conflict / style & audience / taboos / **delivery settings**) → produce the **Core Setting Memo** (including Word file path and formatting conventions)
3. **Stage 2 Structural modeling**: Structure selection + beat-sheet filling + online search to complete → Structural Beat Sheet
4. **Stage 3 Logic stress test**: Motivation audit / cost check / alternative solutions / character authenticity / audience-aftertaste check → Detailed Scene-by-Scene Outline
5. **Stage 4 Secondary-creation polish**: Visual writing / subtext dialogue / genre-rhythm matching / format standardization / information planting / jarring-effect audit
6. **Stage 5 Self-audit**: **6-layer self-checklist** (logic / character consistency / world-building / viewing habits / craft compliance / emotional endpoint) → on passing, use python-docx to generate the Word file for delivery

**Key mechanisms**
- **Final deliverable = Word file**: Delivery of the script in Markdown / plain-text only is prohibited. File path, naming, cover page, fonts, and whether to attach appendices are all confirmed with the user in Stage 1.
- **No delivery without passing the 6-layer self-check**: Logic, character, world-building, viewing habits, craft compliance, emotional endpoint — if any one fails, edit immediately; loop the self-check until all pass.
- **Active retrieval**: When the story involves specific culture / era / professional knowledge, **WebSearch must be used** to avoid fabricating out of thin air.
- **China-US industry differences**: Automatically adapts to the Hollywood writers' room vs. China broadcast regulation, long-form Chinese TV vs. US streaming platform ecosystems.

---

### ② PONY cinecut-plan — Editing Segmentation Planner (upstream supervisor)

| Item | Description |
|---|---|
| **Position** | Translate the script into a "segment battle-plan" that an editor can stitch together and an AI generator can execute from |
| **Input** | Complete text script + genre (TVC / film) + target duration + aspect ratio + platform + music BPM |
| **Output** | **Sole deliverable = 1 XLSX** (7 Sheets) |
| **What it does NOT do** | No art copy, no final prompts, no post-production, no video generation |

**Core mechanisms**
- **Three-stage closed loop**: Rigorous reading (A, exhaustive element list F001…) → Rigorous writing (B) → Rigorous checking (C, 9-item self-check); any failure sends it back to the furnace.
- **Five hard constraints**: 1–15 second per segment, total duration matches exactly, every two adjacent segments share a cut-point, shot size decides duration, adjacent segments must not share the same shot size and angle.
- **Six hard constraints (added 2026-08)**: Duration diversity (≥ 3 values, no single value ≥ 40%).
- **Editing-formula library**: D-series (film D1–D16) + E-series (TVC E1–E18).
- **Anti-laziness rules**: Duration diversity (≥ 3 values, no single value ≥ 40%), full-script comparison (coverage ≥ 95%), no vague omission reasons.
- **Content-completeness iron rules (revised 2026-08)**: zero loss of script elements, balanced character screen time, runtime match (≥ 95%), omission reasons must be specific, sole deliverable is XLSX, columns aligned without shift, no segment-count cap.

**XLSX 7 Sheets**
1. Segment Master (29 columns, including a "full segment elaboration" dual-column, frozen header)
2. Character Sheet (with detailed appearance descriptions)
3. Scene Sheet
4. Prop & Product Sheet
5. Brand Element Sheet (TVC only; non-TVC keeps the sheet with `[None]`)
6. Inter-segment Transition Sheet
7. Segment Group Overview (top contains editing-plan explanation and content-completeness declaration)

**Core idea**: Deliver "editing intent," not "visual copy." Every segment must answer: Why is this segment in this position? What does it latch onto with the segments before and after?

---

### ③ LIRA — Image Generation and Routing Expert (art asset line)

> 📌 **Attribution**: LIRA SKILL was originally developed by [Higgsfield AI](https://higgsfield.ai); this system is licensed to integrate and extend it. See `LIRA SKILL.md` for the full document.

| Item | Description |
|---|---|
| **Position** | A master-level image-prompt optimizer; generates and manages all static reference assets |
| **Input** | PONY's @TAG + appearance-feature description, or the user's image-generation / retouching request |
| **Output** | Character card / scene image / prop image / retouched image + Soul ID |
| **Core capability** | **Model routing** — knows which task uses which model |

**Model Routing Matrix**

| Task | Model |
|---|---|
| Character / casting card / portrait | Higgsfield **Soul 2.0** (or **AI Cast** auto character-card) |
| Scene / environment / cinematic still | Higgsfield **Soul Cinema** |
| Prop / product image | **NBP** / GPT Image 2 |
| Image editing (retouching) | **NBP, always first** |
| Texture repair (skin / fabric) | **Seedream 4.5** (this use only) |
| Last-resort local tweak / angle change | **GPT Image 2** |

**Key mechanisms**
- **Soul ID** locks cross-image character consistency (identity is carried by platform parameters, not by pure text).
- **Anti-failure hard rules**: natural prose rather than keyword stacking; positive description > negative prompts; aspect ratio is a UI parameter and never enters the prompt; guard against illustration-style drift; prompt ≤ 1500–2000 characters.
- **Surgical editing**: minimal CHANGE + full PRESERVE EXACTLY — change one thing at a time.
- **4-D methodology**: Deconstruct → Diagnose → Develop → Deliver.

---

### ④ ACTING — Character Performance System (soul injection)

> 📌 **Attribution**: ACTING SKILL was originally developed by [Higgsfield AI](https://higgsfield.ai); this system is licensed to integrate and extend it. See `ACTING SKILL.md` for the full document.

| Item | Description |
|---|---|
| **Position** | A performance guide that solves "flat-affect faces, fake smiles, dead-fish eyes, puppet-like" AI video characters |
| **Input** | PONY's character setup + story scene |
| **Output** | Character performance master profile + scene performance paragraphs + locked voice prompt (**text**, embedded into the video prompt's performance layer) |
| **Core axiom** | **Acting = behavior under pressure, not the display of emotion** |

**Five scene pillars**
Objective / Obstacle & Stakes / Tactics / Beats / Subtext.

**Core artifact — Performance master profile** (one per character, 150–220 words)
Physical biography · Psychological engine · Vocal signature · Trigger-bound habits (tic + trigger) · Named walk · Mask & cracks ("However, when X…") · Softening target.

**Key mechanisms**
- **Only observable physical behavior**: Never write "he is nervous" — write the trembling lower lip, the heavy swallow.
- **Eye life** (mandatory): micro-saccades, blink rate, catchlights, eyes leading the head turn.
- **States, not transitions**: Write mid-throw, not the process "reach in → pull out → wind up."
- **Ensemble scenes**: Reactions ripple like a wave and stagger; stillness at threat; distance as drama.
- **Performance-scale self-check**: target level 4+ (with paradox/contradiction); level ≤ 2 must be rewritten.

---

### ⑤ CINEDANCE — Video Prompt Director (final execution)

> 📌 **Attribution**: CINEDANCE HIGGSFIELD SKILL was originally developed by [Higgsfield AI](https://higgsfield.ai); this system is licensed to integrate and extend it. See `CINEDANCE HIGGSFIELD SKILL.md` for the full document.

| Item | Description |
|---|---|
| **Position** | Assemble assets + performance + story into the final generatable Seedance 2.5 English video prompt |
| **Input** | PONY's segment elaboration + LIRA's reference @TAG + ACTING's performance text + **optional cine-score-composer music intent** |
| **Output** | Per-segment, drop-into-the-generator **English** video prompts |
| **Core methodology** | Internal 4-D: Deconstruct → Diagnose → Develop → Deliver |

**Final prompt 12-segment architecture**
```text
SCENE CONTEXT / ACTIVE REFERENCES / LOCATION MAP /
FIRST FRAME AND SPATIAL BLOCKING / FORMAT MODE / OPTICS /
CAMERA / ACTION TIMING / PHYSICS / LIGHTING / AUDIO / POSITIVE CONSTRAINTS
```

**Key mechanisms**
- **FOV degree control** (never mm): 47° / 84° / 107° / 29° / 18° / 8°, matched to content type.
- **First-frame occupancy lock**: Frame one already contains all subjects — no empty opening, no delayed reveal.
- **Spatial / gaze / body-orientation lock**: Measurable language ("within 1 meter"), weak words banned ("near / around").
- **Physics lock**: gravity, inertia, friction, contact — no floating, no teleporting, no rubber-CG feel.
- **Lighting priority lock**: Lighting is a constraint, not decoration — guard against flat light and beauty fill.
- **Context isolation**: Each segment is a sealed document, carrying no stale @TAGs, no scene numbers, no leftovers from previous shots.
- **Silent self-check**: Before output, run through every item; deliver only the English prompt, never analysis.
- **Risk diagnostics (D2)**: empty first frame / characters entering late / useless establishing shot / landmark distance / reversed gaze / ambiguous orientation / left-right flip / wrong camera side / lens drift to "middle" / flat light / reference overwritten by prose / stale @TAG / extra characters / wrong-hand props / floating motion / wrong dialogue timing / reference used as framing / multi-shot continuity loss — any risk adds a short inline lock.

---

### ⑥ cine-score-composer — Film Scoring (audio line)

| Item | Description |
|---|---|
| **Position** | A complete film-scoring Skill covering director communication + script analysis + Suno/Udio AI music prompt generation |
| **Input** | Script / storyboard + the director/user's answers to the 11 core questions |
| **Output** | **Score Brief template** (7-chapter structured document) + Suno/Udio English prompt pack |
| **Core methodology** | Industry-leading workflow: 3 rounds of Spotting Session simulation + 5-dimension script analysis + Suno prompt generation |

**7-stage end-to-end workflow**
1. **Stage 1 Script analysis**: 5-dimension coarse analysis (scene list / character list / coarse emotional curve / narrative structure / subtext) → `script-analysis.json`
2. **Stage 2 Round-1 communication** (3 questions): Anti-Reference (auditory lightning rod) / Temp Track stance / Score POV
3. **Stage 3 Round-2 communication** (4 questions): Physical texture / sound-picture boundary / sound taboos / emotional-extreme strategy
4. **Stage 4 Round-3 communication** (4 questions): Character subconscious subtext / time perception / score coverage / emotional polarity
5. **Stage 5 Score-plan generation**: Look up techniques by genre paradigm (sci-fi / psychological thriller / A24 horror / epic / animation / Star Wars / game loop)
6. **Stage 6 Suno/Udio prompt generation**: Per-scene English prompt (Genre / Mood / BPM / Key / Orchestration / Era / Vocal / Spatial / Dynamics / Special Techniques)
7. **Stage 7 Score Brief output**: 7-chapter structured document

**Score Brief 7-chapter structure**
1. Project meta info (title / duration / genre / platform / budget / style baseline)
2. Acoustic worldview (World Brief) — physical texture / boundaries / Anti-Reference
3. Character theme library (Leitmotif Bible) — each major character 1–2 motif fragments + mode + instrumentation
4. Emotion arc & scene-by-scene score sheet
5. Emotional extremes and "no-music" design
6. **Suno/Udio prompt pack** (full-cut theme + per-scene + alternatives)
7. Delivery & iteration guide (Spotting checklist / Temp Track pitfalls / Stems / mixing suggestions)

**11-question communication SOP core**
- **Round 1 (reverse mine-sweep, mandatory)**: Q1 Anti-Reference / Q2 Temp Track / Q3 Score POV
- **Round 2 (acoustic worldview)**: Q4 physical texture (mandatory) / Q5 sound-picture boundary / Q6 sound taboos / Q7 emotional extremes (mandatory)
- **Round 3 (narrative & time)**: Q8 character subconscious subtext (mandatory) / Q9 time perception / Q10 score coverage (mandatory) / Q11 emotional polarity

**Core methodology — Four dictionaries + one mapping table**
- **D1 Technique dictionary**: Leitmotif / Mickey Mousing / BRAAAM / Ostinato / Wall-to-Wall / Polyrhythm / Harmonic Stasis / Dovetailing / Octave Doubling / Counterpoint / Canon / By-cord / Hocketus / **Shepard Tone** / **Sub Drop** / Call and Response / Meter Change / Reverse Reverb / Octatonic / Dies Irae / Williams major sixth / ASMR / Infrasound / Tone Cluster / Octatonic Mirror / Foley quantization
- **D2 Instrumentation dictionary**: Strings / woodwinds / brass / percussion / keyboards / electronic synthesizers / vocals / specialty instruments
- **D3 Mode dictionary**: Major/minor / Ionian / Dorian / Phrygian / Lydian / Mixolydian / Aeolian / Locrian / octatonic / pentatonic
- **D4 Rhythm dictionary**: BPM range / Polyrhythm / Metric Modulation / Ostinato / syncopation / Rubato
- **D5 Emotion-technique mapping table**: tension → Shepard Tone + Polyrhythm; horror → Infrasound + Reverse Reverb; epic → BRAAAM + Wall of Sound; intimate → ASMR + string harmonics ……

**Key mechanisms**
- **"The cardinal sin is opening with 'what style would you like'"**: A professional composer should dig for intent like "a psychologist + a sound architect," asking first "what must this absolutely NOT sound like" to cut 80% of wrong directions.
- **Fast path**: When the director proactively gives clear preferences (e.g., "Nolan-style but no BRAAAM"), skip the relevant questions and jump to Stage 5.
- **Platform limits & compensations**: Suno/Udio ≤ 4 minutes (split into 90-second segments and stitch) / hit points are not controllable (add "sync point at MM:SS, hit on downbeat") / vocals with random lyrics (force "instrumental" field) / low instrumentation precision (split into 3–4 stems) / silence cannot be generated (state explicitly "sparse, dramatic silences").
- **Relationship with the visual side**: Complementary to CINEDANCE (CINEDANCE generates picture + score serves the picture); complementary to ACTING (character consistency + character-theme leitmotif); unrelated to LIRA.

---

## 4. Full Workflow

| Step | Skill | Action | Output |
|:--:|---|---|---|
| **Step 0** | — | Confirm creative type + genre / duration / aspect ratio / platform / BPM | Input check passes |
| **Step 1** | ① screenplay | Input recognition → 20+ question deep diagnosis → structural modeling → logic test → secondary-creation polish → 6-layer self-check | Word screenplay (with optional Core Setting Memo, Structural Beat Sheet, etc.) |
| **Step 2** | ② PONY | Read script → exhaustive element list → choose formula → segment → design cut-points → 9-item self-check | XLSX segment battle-plan (7 Sheets) |
| **Step 3a** | ③ LIRA | Generate character card / scene image / prop image per @TAG, bind Soul ID | Reference image set + Soul ID |
| **Step 3b** | ④ ACTING | Write performance master profile for each major character + scene performance paragraphs + voice prompt | Character performance text |
| **Step 3c** | ⑥ cine-score-composer | 5-dimension script analysis → 11-question communication → score plan → Suno/Udio prompts | Score Brief + music prompt pack |
| **Step 4** | ⑤ CINEDANCE | Per-segment assembly: segment elaboration + @TAG references + performance text → English video prompt | Per-segment video prompts |
| **Step 5a** | AI platform (video) | Feed each segment's prompt + reference images into Seedance 2.5 / Kling / H3 for generation | Per-segment video assets |
| **Step 5b** | AI platform (audio) | Feed each scene's Suno/Udio prompt for generation | Score stems / full-cut score |
| **Step 6** | Human editor | Stitch per PONY's cut-points (first/last frame / cut type / matching element) + score sync | Finished cut + final picture-sound-locked version |

> **Parallel notes**:
> - Steps 3a (LIRA), 3b (ACTING), and 3c (cine-score-composer) are independent and can run as **three parallel tracks** after PONY's output, with Step 4 (CINEDANCE) and Step 5b (score) doing the final assembly.
> - The visual line (Steps 3a/4/5a) and the audio line (Steps 3c/5b) run naturally in parallel, converging at the editing bench (Step 6).

---

## 5. Skill Collaboration & Data Flow

The whole system is stitched together by **unified @TAGs, structured artifacts, and file hand-offs**:

| Data flow | Content |
|---|---|
| **screenplay → PONY** | Word screenplay (.docx) + Core Setting Memo + Structural Beat Sheet → input for segment planning |
| **PONY → LIRA** | Character / scene / prop sheets' `@TAG` + "detailed appearance" column → basis for image generation |
| **PONY → ACTING** | Character setup + scene segments + cut-points → core of the performance profile |
| **PONY → cine-score-composer** | Full script + segment table + per-segment emotion / shot size / duration → scene granularity for the score plan |
| **LIRA → generation platform** | Reference images + Soul ID upload → become native handles `@SCENE1`, `@HERO1` referenceable by CINEDANCE |
| **ACTING → CINEDANCE** | Performance master profile + scene performance paragraphs → fill the video prompt's character / action / performance parts |
| **cine-score-composer → CINEDANCE** | Scene emotion curve + hit points + score intensity → fill the video prompt's AUDIO section / cue beat sync |
| **cine-score-composer → audio generation** | Suno/Udio prompt pack → feed into score stem / full-cut generation |
| **PONY → editor** | Each segment's "cut-points" (first frame / last frame / cut type / matching element) → final stitching interface |

> **Consistency iron rule**: The same @TAG must use identical wording across different Skills and different segments, otherwise characters / props / scenes will drift across segments.
> **Version iron rule**: When the screenplay's Word file changes, PONY must redo segmentation (unless the change is purely polish without adding/removing scenes or dialogue).

---

## 6. Quick-Reference Matrix

| Dimension | screenplay | PONY | LIRA | ACTING | CINEDANCE | cine-score-composer |
|---|---|---|---|---|---|---|
| **Owns** | Story / structure / character / dialogue | Structure / editing | Static assets | Character performance | Final camera | Sound / score |
| **Input** | Spark / outline / source work | Script | @TAG + description | Character + story | Elaboration + assets + performance + music intent | Script + director answers |
| **Output** | Word screenplay + memo | XLSX | Reference images + Soul ID | Performance text | English video prompt | Score Brief + Suno prompts |
| **Method** | Five-mentor system + 6-layer self-check | Three-stage A/B/C + 7 Sheets | 4-D + model routing | Five Pillars + master profile | 4-D + 12-segment architecture + D2 risk diagnostics | 7 stages + 11-question communication + 4 dictionaries |
| **Language** | Chinese-English bilingual (script body per user) | Chinese tables | English prompt | English profile | English prompt | English prompt |
| **Boundary** | No segmentation / no art / no video / no score | No art / prompts | No video generation | No camera / lighting | No art assets | No image generation / no editing segmentation |
| **Downstream consumer** | PONY | LIRA / ACTING / CINEDANCE / cine-score-composer | CINEDANCE | CINEDANCE | AI video platforms | Audio platforms + CINEDANCE |

---

## 7. Usage Notes & Common Pitfalls

1. **Order cannot be reversed**:
   - screenplay must precede PONY (otherwise segmentation has nothing to base on).
   - PONY's segment table must exist before LIRA / ACTING / cine-score-composer can run in parallel; CINEDANCE finally assembles.
2. **@TAG consistency throughout**: Once named by PONY, LIRA / ACTING / CINEDANCE must not rename them — avoid orphan references.
3. **CINEDANCE output must be English**: This is a hard rule — Chinese prompts dramatically reduce Seedance's controllability.
4. **1–15 seconds per segment**: Anything longer must be split; this is the AI video platform's physical ceiling.
5. **ACTING only owns performance, not camera**: The performance profile must never contain camera / lighting / color — those belong to CINEDANCE.
6. **Always use NBP first for retouching**: LIRA's editing order is NBP → Seedream (texture) → GPT Image 2 (last resort).
7. **Identity carried by Soul ID, not text**: Cross-segment character consistency is conveyed via platform parameters; text serves only as auxiliary anchor.
8. **Cut-points are the lifeline of stitching**: PONY's defined first/last frames / matching elements must be strictly respected by CINEDANCE and the editor.
9. **Aspect ratio / resolution are UI parameters**: Always choose them in the platform UI — never write them into the prompt text.
10. **Positive description beats negative description**: Image models have no negative prompts; use "clean, dry skin" instead of "no acne."
11. **screenplay final deliverable must be a Word file**: Plain text / Markdown delivery is considered incomplete; any 6-layer self-check failure means no delivery.
12. **Score communication starts with "what must this absolutely NOT sound like"**: Round 1, Question 1 (Anti-Reference) cuts 80% of wrong directions. Asking "what style do you want" up front is forbidden.
13. **Score prompts must force instrumental**: Suno/Udio vocal lyrics are uncontrollable; film-score scenes must explicitly include "instrumental."
14. **Score ≥ 4 minutes must be split**: Single-generation cap is 4 minutes; longer scenes split into 90-second segments and stitch.
15. **screenplay version change triggers PONY redo**: Unless purely polish, segmentation must be redone.

---

## 8. Real Example: A 15-Second Brand Spot

Take "a 15-second JD brand spot" as an example to show how the six Skills relay:

| Stage | Skill action | Key output |
|---|---|---|
| **Step 0** | User gives a one-line spark: "Make a 15-second JD brand spot emphasizing one-stop full-category shopping." | Genre (TVC) + duration (15s) + aspect ratio (21:9) + platform (Seedance 2.5) + BPM (120) |
| **Step 1** | **screenplay** completes 5 stages → outputs a Word short-film script (setup / digital showroom → home & fashion → fresh-food supermarket → lifestyle services → logistics & government-enterprise) + Core Setting Memo + Structural Beat Sheet | `JD_TVC_20260820.docx` |
| **Step 2** | **PONY** reads the script, identifies 5 scenes, applies the E-series TVC formula, segments into 5 shots + 4 camera-movement transitions, total exactly 15 seconds | Segment battle-plan XLSX, defining @SCENE1–@SCENE5, per-segment FOV, camera move, cut-points (visual-matching HARD CUT) |
| **Step 3a** | **LIRA** generates 5 scene reference images per @SCENE1–@SCENE5 (Soul Cinema, cinematic-still quality, 21:9) | 5 anchor reference images + bound handles |
| **Step 3b** | **ACTING** judges this cut as **pure product / no characters** display, skips character performance profiles (or writes only minimal-state notes for any model that may appear) | No performance paragraphs / minimal state notes |
| **Step 3c** | **cine-score-composer** runs the 11-question communication (avoid "big-data AI vibe" → Temp Love modern electronic + lead violin / POV = god-view / physical texture = glass + steel / emotional extreme = anti-climactic silence / score coverage = Wall-to-Wall / polarity = undercurrent beneath beauty) → generates per-scene Suno prompts + Score Brief | 5 score prompts + full-cut Score Brief |
| **Step 4** | **CINEDANCE** assembles per segment: FOV degree (84° wide-angle main, 47° standard bookends), first-frame occupancy lock, physics lock (product gravity / contact / reflections), lighting lock (high-key cold white 6500K, no flat light), text-readability lock, AUDIO layer hooked to score's BPM and emotional anchors | 5 English video prompts |
| **Step 5a** | Feed Seedance 2.5 to generate per segment | 5 video assets |
| **Step 5b** | Feed Suno/Udio to generate 5 score segments | 5 score stems |
| **Step 6** | Editor stitches per PONY's cut-points (matching points of white walls / white floor / product silhouettes) + score sync + subtitle hold | 15-second finished cut + final picture-sound-locked version |

**Key points**:
- In this example, ACTING barely participates (no characters), but for a narrative film, ACTING's performance profile becomes the core source of CINEDANCE's prompt performance layer.
- cine-score-composer cannot be skipped — even TVCs need rhythmic music to drive emotion.
- screenplay's Core Setting Memo directly determines the world hard-boundaries for the subsequent 5 Skills (e.g., "products always centered, frame always clean").

---

## 9. File Manifest

| File | Corresponding Skill | Origin | Role |
|---|---|---|---|
| `screenplay_skill_v2.md` | ① screenplay | **Pony-original** | Scriptwriting / revision system instructions (v2.1, 2026-08-19 reconstituted) |
| `PONY cinecut-plan SKILL v1.1 814.md` | ② PONY cinecut-plan | **Pony-original** | Editing segmentation planning system instructions (v1.1, 2026-08-14 revised) |
| `LIRA SKILL.md` | ③ LIRA | **Higgsfield AI-original** | Image generation & routing system instructions |
| `ACTING SKILL.md` | ④ ACTING | **Higgsfield AI-original** | Character performance system instructions |
| `CINEDANCE HIGGSFIELD SKILL.md` | ⑤ CINEDANCE | **Higgsfield AI-original** | Video prompt director system instructions |
| `cine-score-composer-SKILL-COMPLETE.md` | ⑥ cine-score-composer | **Pony-original** | Film scoring system instructions (complete merged version) |

> **Source notes**: The "Origin" column lists each Skill file's original developer. The three Higgsfield AI core Skills (LIRA / ACTING / CINEDANCE) were originally released by [Higgsfield AI](https://higgsfield.ai); this system (**PONY ATELIER · AI Cinema Pipeline**) is licensed to integrate, extend, and commercially use them. The three Pony-original Skills (screenplay / PONY cinecut-plan / cine-score-composer) were independently developed by Pony to specifically complete the upstream and downstream stages of the three Higgsfield Skills. The entire pipeline architecture (hand-off protocol between the six Skills, @TAG protocol, file-exchange conventions, collaboration workflow) was independently designed by Pony.

---

*This README describes a collaborative pipeline: six Skills with defined roles, sequential hand-offs (or parallel collaboration), collectively turning creative inspiration into a controllable, generatable, deliverable, cinematic AI film product (visual + audio). The system is published by **PONY ATELIER** (designed and maintained by Pony); the three core Skills were originally provided by [Higgsfield AI](https://higgsfield.ai).*
