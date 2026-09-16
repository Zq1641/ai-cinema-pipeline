# PONY ATELIER · AI Cinema Pipeline

> **This is not yet another AI video-generation Skill. This is a shippable AI film production pipeline.**

---

## About This System

**PONY ATELIER · AI Cinema Pipeline** is an end-to-end AI film production pipeline designed and maintained by **Pony**, composed of six Skills working in concert. The Skill roster follows a **3 + 3 dual-layer architecture**:

| Layer | Three Skills | Origin |
|---|---|---|
| **Core Layer (Higgsfield-original)** | **LIRA SKILL** / **ACTING SKILL** / **CINEDANCE HIGGSFIELD SKILL** | Originally developed by [Higgsfield AI](https://higgsfield.ai) |
| **Extension Layer (Pony-original)** | **screenplay SKILL** / **PONY cinecut-plan SKILL** / **cine-score-composer SKILL** | Originally developed by Pony, specifically designed to complete the upstream and downstream of the three Higgsfield Skills |

**Core contributions of PONY ATELIER** (independently delivered by Pony):
- Hand-off protocol between the six Skills (@TAG protocol, file-exchange conventions)
- End-to-end pipeline architecture (a six-craft relay workflow)
- Self-check mechanism design (six-layer self-check / nine-item self-check / eleven-question SOP)
- Cross-platform translation conventions (video / image / music multi-platform adaptation)
- Industry methodology codification (Hollywood five-mentor system, Hollywood composer 11-question communication SOP)

The three Higgsfield core Skills were originally developed by the Higgsfield AI team; this system is licensed to integrate, extend, and commercially use them. Any reference, commercial use, or redistribution of the three Higgsfield Skills must comply with Higgsfield AI's own licensing terms.

---

## Opening: Does every AI generation die at the "looks okay enough" stage?

Open an AI video tool. Feed in a script prompt. Wait 30 seconds.
You get a piece of footage that's **watchable but unusable** —

> The character suddenly face-swaps; the product's lighting clips through itself; the camera freezes mid-air; the editor can't find matching cut points; the score has no relation to the picture.

The vast majority of "AI film / AI web-drama Skills" on the market are essentially **a prompt template + a usage manual**:

- They can generate images, **but cannot guarantee character consistency**
- They can generate video, **but cannot assemble into a finished cut**
- They can generate music, **but cannot sync it to the picture**
- They can write scripts, **but cannot let AI shoot them directly**

They are tools, not pipelines.

## What we build is a pipeline.

`PONY ATELIER` is an **end-to-end, industrial-grade** AI film production pipeline, composed of **six Skills with clear roles, mutual hand-offs, and mutual cross-checking** —

| # | Skill | Role |
|:--:|---|---|
| ① | **screenplay** | Screenwriter |
| ② | **PONY cinecut-plan** | Editor |
| ③ | **LIRA** | Art Director |
| ④ | **ACTING** | Performance Director |
| ⑤ | **CINEDANCE** | Director |
| ⑥ | **cine-score-composer** | Composer |

Six crafts, **one pipeline**, covering the entire path from "a one-line spark of inspiration" to "a deliverable finished cut + a cinematic score."

---

## Five Differentiators: Putting clear daylight between us and "web-drama Skills"

### ① Starting at the source, not at the script

Other Skills assume the script already exists. **More than 80% of projects die at the "no script" step.**

`screenplay` is a true screenwriter — trained under **five Hollywood mentors**: **Robert McKee** (character arc), **Blake Snyder** (Save the Cat 15 beats), **Joseph Campbell** (Hero's Journey), **Syd Field** (three-act structure), **John Truby** (22-step structure). A five-stage workflow (input recognition → deep diagnosis → structural modeling → logic stress test → secondary-creation polish) + a **six-layer self-checklist**.

The final deliverable is not a Markdown file — it's a **Hollywood-formatted, beautifully typeset .docx screenplay**.

### ② Not one person writing prompts, but six crafts relaying

Ordinary Skills make a single prompt carry everything; the result is **"prompts grow longer and messier, and AI gets confused too."**

Our approach is to **split "writing one prompt" into six crafts**:

```
Screenwriter owns story.   Editor owns pacing.    Art Director owns look.
Performance owns soul.     Director owns camera.  Composer owns sound.
```

Each Skill has **clear inputs and outputs, strict boundaries, and a unified @TAG protocol**. For a 30-second TVC with five segment prompts: PONY outputs the segment table, LIRA outputs the reference images, ACTING outputs the performance profile, CINEDANCE outputs the English camera prompts, cine-score-composer outputs the Suno/Udio music prompts — **finally, CINEDANCE assembles everything into a single final prompt ready for Seedance 2.5**.

**This is not AI writing prompts. This is a film crew writing prompts.**

### ③ Triple self-check mechanism, not "generated = deliverable"

The acceptance bar for ordinary Skills is "looks okay enough."
Our acceptance bar is **three industrial gates**:

| Gate | Skill | Self-check content |
|---|---|---|
| **6-layer self-check** | screenplay | Logic / character consistency / world-building / viewing habits / craft compliance / emotional endpoint |
| **9-item self-check** | PONY | Element coverage / duration diversity / cut-points / shot-size rationality / column alignment / … |
| **11-question SOP** | cine-score-composer | Anti-Reference / Temp Track / POV / physical texture / emotional extremes / … |

**Any single failure → immediate return to the furnace.**
This is not an efficiency tool. This is quality control.

### ④ Treating AI platform physical limits as "hard constraints," not "soft suggestions"

Many Skills treat "AI video segments should be 5-10 seconds" as optional.
We treat it as **an impassable physical ceiling**:

- **1-15 second hard ceiling per segment** — anything longer must be split, no exceptions
- **Duration diversity ≥ 3 values, no single value ≥ 40%** — eliminate "the whole cut uses 10 seconds to fill time"
- **Fixed model routing matrix** — Soul 2.0 / Soul Cinema / NBP / Seedream 4.5 / GPT Image 2, **which task uses which model is nailed down** — no "any of them works"
- **Suno/Udio ≤ 4 minutes** — long scenes split into 90-second segments and stitched
- **FOV degrees (never mm)** — 47° / 84° / 107° / 29° / 18° / 8°, matched to content type
- **Aspect ratio / resolution are UI parameters** — never written into prompt text

**AI generation isn't black magic. It has physical limits. We respect them, so generation is stable.**

### ⑤ Anti-slop: Write what's executable, not "adjectives"

This is the most easily overlooked differentiator — and the one that creates the widest gap.

| Ordinary Skills write | We write |
|---|---|
| "Sunset glows on her profile, tender and melancholy" | "MCU side-backlight, emotional landing point, set up the next ECU eye-cut for shot-size progression" |
| "Product slowly rotates, light flows, premium texture" | "ECU product 180° rotation, Hero Moment, landing on BPM strong beat #4" |
| "The shot is very cinematic" | "FOV 84° wide-angle, 5s slow push-in, fingertip presses the noise-reduction key, frame closes when the key travel bottoms out" |
| "He wants to mask his inner fear" | "He clenches his fist, knuckles white, violently sweeps the glass off the table, shards spray" |
| "Add an epic background score" | "Cinematic hybrid score, 92 BPM, D minor, sustained brass + sub-bass, wall-to-wall, hit on downbeat at 0:48" |
| "He is nervous" | "Lower lip trembles slightly, one heavy swallow, blink rate drops from 15/min to 6/min" |

**The audience's feeling is not what a prompt should write.**
**Shot size, camera move, first/last frame, FOV degrees, BPM, mode, instrumentation, tic+trigger — those are.**

---

## Six Crafts, Each Capable of Standing Alone

**① screenplay** — Hollywood five-mentor system + Word screenplay delivery. Starting from a one-line spark, going through 5 stages × 20+ questions, producing an industrial-grade screenplay that is beautifully typeset and passes self-check.

**② PONY cinecut-plan** — The commercial editor's "segment battle-plan." Its sole deliverable is a single XLSX with **7 Sheets** (segment master table 29 columns / character table / scene table / prop table / brand-element table / inter-segment transition table / segment-group overview). **Input is the script; output is a segment plan an editor can directly stitch together and AI can directly execute.**

**③ LIRA** — A master-level image-prompt optimizer. **4-D methodology + model routing matrix** — knows which task uses which model. Soul ID locks character consistency across images; surgical CHANGE + PRESERVE EXACTLY — **one thing changed at a time**.

> 📌 **Attribution**: LIRA SKILL was originally developed by [Higgsfield AI](https://higgsfield.ai); this system is licensed to integrate and extend it.

**④ ACTING** — **"Acting is behavior under pressure, not the display of emotion."** Five Pillars (Objective / Obstacle / Tactics / Beats / Subtext) + performance master profile (150-220 words: physical biography / psychological engine / vocal signature / tic+trigger / named walk / mask & cracks) + locked voice prompt. **Specifically cures AI video characters' "flat-affect faces, fake smiles, dead-fish eyes."**

> 📌 **Attribution**: ACTING SKILL was originally developed by [Higgsfield AI](https://higgsfield.ai); this system is licensed to integrate and extend it.

**⑤ CINEDANCE** — The final executive director. **12-segment English prompt architecture** + four inline locks (first-frame placeholder lock / spatial gaze lock / physics lock / lighting-priority lock) + D2 risk diagnostics covering 18 failure modes. **Delivers only English prompts, no analysis output** — these are the director's instructions to the AI camera crew, not commentary for the audience.

> 📌 **Attribution**: CINEDANCE HIGGSFIELD SKILL was originally developed by [Higgsfield AI](https://higgsfield.ai); this system is licensed to integrate and extend it.

**⑥ cine-score-composer** — Composer + sound architect. **3 rounds of Spotting Session × 11-question communication SOP** + **5-dimension script analysis** + **four dictionaries (technique / instrumentation / mode / rhythm) + one emotion-technique mapping table**. Final output: a 7-chapter structured Score Brief + Suno/Udio English prompt pack.

> "The cardinal sin is opening with 'what style would you like.'" — **Instead open with "what must this absolutely NOT sound like," and 80% of wrong directions are eliminated.**
> This is the Hollywood composer's standard opening, not our invention. But most AI Skills have never heard of it.

---

## Cross-Platform: One Pipeline, Feed Every AI Generation Platform

```
Video side  →  Seedance 2.5 / Kling / MINIMAX H3
Image side  →  Higgsfield Soul 2.0 / Soul Cinema / AI Cast / NBP / Seedream 4.5 / GPT Image 2
Music side  →  Suno / Udio
Script side →  Word .docx (Hollywood standard layout)
Edit side   →  XLSX 7 Sheets (Premiere / DaVinci / FCP compatible)
```

**Not locked to one platform — we write "translation-friendly" prompts, so the output of this pipeline runs anywhere.**

---

## Who's Using This System

| Scenario | Typical usage | Cycle |
|---|---|---|
| **Brand TVC (15/30s)** | screenplay micro-creation → PONY E-series formula → LIRA anchor images → CINEDANCE + score | 3-5 days |
| **Micro drama (1-3 min/episode)** | screenplay micro-creation mode → PONY strong-hook segmenting → music rhythm hit-points | 5-7 days/episode |
| **Feature / short-film previz** | screenplay five-stage → PONY full segmenting → LIRA character/scene cards → ACTING performance profile → CINEDANCE camera prompts → cine-score-composer theme score | 2-4 weeks |
| **Game CG / PV** | cine-score-composer theme score + ACTING playable-character performance profile + CINEDANCE previz | 1-2 weeks |
| **Ads / MCN / individual creators** | One person as the entire crew, running the full pipeline end-to-end | Depends on the project |

---

## Final Word

This is not another "AI one-click Hollywood blockbuster" gimmick.
This is an **engineering solution that acknowledges "AI video has physical limits, cinema has industrial workflows, and prompts cannot solve everything."**

Every gate, every constraint, every anti-slop rule comes from **real production scars**:

Failed assets. Lighting that clipped through geometry. Scores that didn't match the picture. Jump-cut assemblies. Out-of-character roles. Hollow scripts. AI that looked like AI.

**We wrote the scars we hit into the Skills' hard constraints.**
**We packaged industrial workflows into LLM-executable procedures.**
**We turned "uncontrollable AI-generated content" into "AI-generated content controllable by pipeline."**

---

> **Not faster — more controllable.**
> **Not smarter — more professional.**
> **Not AI replacing cinema — AI finally entering cinema's industrial pipeline.**

---

*PONY ATELIER · AI Cinema Pipeline — composed of six Skills working in concert: screenplay / PONY cinecut-plan / LIRA / ACTING / CINEDANCE / cine-score-composer. LIRA / ACTING / CINEDANCE HIGGSFIELD SKILL are originally developed by [Higgsfield AI](https://higgsfield.ai); screenplay / PONY cinecut-plan / cine-score-composer and the entire pipeline architecture are originally developed by Pony.*
