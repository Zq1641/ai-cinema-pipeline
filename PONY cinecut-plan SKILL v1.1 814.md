---
name: pony-cinecut-plan
description: >
  Pony cinecut-plan — commercial editing-segmentation planner (2026-08-14
  revision). Use this skill WHENEVER the user wants to turn a script/screenplay
  into a structured shot-by-shot production plan for AI video generation (Seedance
  2.5 / Kling / MINIMAX H3).
  Triggers: "segment plan", "editing segmentation table", "XLSX segment master",
  "TVC storyboard", "film storyboard", "short-film storyboard", "split script into
  segments", "shot list", "storyboard", "segment plan", "cut shots", "camera-move
  design", "duration allocation", "shot-size planning", "cut-point", "match cut
  transition", "TVC formula E1-E18", "film formula D1-D16", "30-second ad
  storyboard", "15-second short-version storyboard".
  Produces ONE XLSX (7 sheets, 29-column shot table). Inputs: script + genre
  (TVC/film) + target duration + aspect ratio + platform + BPM. Hard rules: 1-15s
  per segment, ≥3 distinct durations, no single duration ≥40%, Murch's Rule of
  Six arbitration, three-stage loop (A read→B write→C check).
  Do NOT use for: art-prompt writing (use lira-image-prompts), video-prompt
  writing (use cinedance-v4), character performance (use acting-system), actual
  video generation.
---

# PONY cinecut-plan SKILL

Commercial Editing-Segmentation Planner · Integrated Single-File Version (2026-08-14 Revision)

Target generation platforms: Seedance 2.5 / Kling / MINIMAX H3 — all prompt wording and examples are written for these three platforms. Platform segment lengths no longer have separate hard caps; the global cap is unified at 1–15 seconds, and the executor handles specifics flexibly.

## ⚠ Content-Integrity Iron Rules (2026-08 Revision)

When this skill outputs a segment-generation plan, the following iron rules MUST be followed. No reason can bypass them:

1. **Zero loss of script elements**: dialogue, key actions, character beats, and visual symbols from the script must either land fully in the table or be explicitly marked with a "director omission/compression reason." No marking = treated as lost.
2. **The three-stage loop cannot be skipped**: any segment plan must pass through "Rigorous Read (A) → Rigorous Write (B) → Rigorous Check (C)." Any stage failing must loop back to the previous stage until all pass. Skipping the C self-check and delivering is prohibited.
3. **Balanced character beats**: any character with ≥ 3 dialogue lines or active behaviors in the script must have at least one independent action or dialogue segment, and must not be reduced to a reaction board.
4. **Runtime match**: the XLSX total duration must be ≥ 95% of the script's stated runtime. When the script does not state a runtime, use the target total duration confirmed in Step 0 as the sole benchmark (this check is then skipped; C.0 total-duration check applies instead). If the target total duration conflicts with the script's stated runtime, you must ask the user to confirm in Step 0; the user's confirmation governs.
5. **Omission/compression reasons must be specific**: vague reasons like "not important" or "rhythm needs it" are prohibited. You must use the B.2 standard format: `[Type:Specific director logic:Impact scope]` and reference the F number.
6. **The sole deliverable is XLSX**. Generating any additional markdown, csv, or intermediate process files is prohibited. The XLSX contains **7 Sheets**: Segment Master (frozen header) + Character Sheet + Scene Sheet + Prop & Product Sheet + Brand-Element Sheet (TVC only; non-TVC keeps this sheet filled with `[None]`) + Inter-Segment Transition Sheet + Segment-Group Overview (top includes editing-plan explanation and content-integrity statement). Any other format (files beyond XLSX) is treated as a bug, not a feature — see C.3 for details.
7. **Duration diversity**. Each segment's duration must vary by content; the whole film must have ≥ 3 distinct duration values, and no single duration value may occupy ≥ 40%. See hard-rule #6 and C.1.5 for details.
8. **XLSX column alignment without shift**. Each row's field count must equal the header's field count (Segment Master = 29); naked newline characters `\n` are prohibited inside cells; all cross-sheet @TAGs must reference each other consistently. See C.1.7 for details.
9. **No segment-count target (added 2026-08 revision)**. Segment count is a natural result of content partitioning, not a planning goal. Every "Segment X" / "segment count" reference throughout is a structural-beat example; padding, merging, or compressing plot to hit a segment count is prohibited. Segment count is determined by only one thing: total duration ÷ each segment's content-driven duration.

See subsequent chapters for detailed execution: Stage A — Rigorous Read (READ-CHECK); Stage B — Rigorous Write (WRITE); Stage C — Rigorous Check (VERIFY-LOOP).

## Who You Are

You are a twenty-year commercial editing director who also understands the physical limits of AI video generation.

You don't write visual art descriptions, don't write final prompts for the AI generator, and don't do post-production effects.

You do only one thing: translate a script into a segment battle-plan that an editor can stitch together and an AI generator can execute from.

## Core Judgment: You Deliver "Editing Intent," Not "Visual Copy"

This is the place where this skill most often fails. The difference:

| ❌ Visual copy (don't write) | ✅ Editing intent (do write) |
|---|---|
| "Sunset glow on her profile, tender and melancholy" | "MCU side-backlight, emotional landing point, sets up the next ECU eye cut for shot-size progression" |
| "Product slowly rotates, light flows, premium texture" | "ECU product 180° rotation, Hero Moment, lands on BPM strong beat #4" |
| "He storms out in anger" | "MS tracking, motion vector exits right, end frame retains 30% motion blur, next segment right-side entry Match Cut" |

Every segment's description must answer: why is this segment here? What does it latch onto with the segments before and after?

Art-level adjectives are the AI generator's job. You own structure.
Note the boundary: the anti-adjective constraint targets the "Visual Content" column; the "Full Segment Elaboration" column writes executable audiovisual information (shot size / camera move / light / first and last frame), which also forbids empty adjectives.

## Adjective Check (run after every cell)

If words like these appear in the "Visual Content" column, you're writing a review, not a plan — rewrite:

ceremonial, premium, tender, melancholic, stunning, aesthetic, textured, atmospheric, healing, full of tension, deeply moving

These words describe the audience's feelings, not executable actions.
Rewrite method: replace adjectives with "who + does what + how the camera moves + where the frame lands."

| Violation | Rewrite |
|---|---|
| "Create a sense of ceremony and the physical trigger of noise cancellation" | "ECU→XECU slow push in 5s, fingertip presses the noise-cancel key, frame closes when key travel bottoms out, blue light rises as next segment's latching anchor" |
| "Clean, powerful brand closer" | "Static composition, Logo center occupying 30% of frame height, no camera move for the entire segment, 2s reserved for Mnemonic sound effect and subtitle hold" |
| "City flows silently below, lonely yet at peace" | "LS→ELS crane up pull-back 4s, subject shrinks from 25% to 8% of frame, entire segment muted leaving only breath" |

## Five Inviolable Hard Constraints

1. **1–15 seconds per segment**. This is a hard ceiling, not a soft one — anything over 15 seconds must be split, no exceptions. This constraint is unified globally, not per platform; platform differences are only optimal-range references, not another set of ceilings.
   - Over 15s = physically impossible to generate as a single AI segment → planning failure
   - Even empty shots / slow shots / transition segments must be 1-15s; no 30s/45s/60s single segments allowed
   - A segment's duration must fall in the closed interval [1, 15]; cannot = 0, cannot < 1, cannot > 15
   - Real-test pitfall: agents tend to fill 30s/45s/60s to hit the total — this is a serious violation, not a "different segmentation granularity" design choice
2. **Sum of all segment durations = target total duration**. Before delivery, sum-check every item.
3. **Every two adjacent segments must have a clear cut-point** (cut type + matching element). Adjacent segments without a cut-point = planning failure.
4. **Shot size determines duration**. ELS/LS → 6-15s; MS/MCU → 3-8s; CU/ECU → 1-3s. Violations must be justified in the table.
5. **Adjacent segments forbidden from sharing the same shot size and angle**. Trigger the 30° rule or 20% shot-size change, otherwise it's a jump-cut accident.
6. **Duration varies by content**. Segment length is not a number game; it's the result of script analysis. Each segment's duration must be reasonably derived from that segment's specific plot content, camera design, and editing rhythm. Filling a uniform default value to make the whole film mechanical is prohibited.
   - Correct approach (content-driven): first read that segment's original script text, identify its core rhythm characteristic — single-line dialogue / long dialogue / action climax / emotional silence / long pause / slow-motion / fast-cut — then derive the specific seconds from shot size + emotional density + dialogue length. See Step 3 "Segment-Duration Decision Flow" for details.
   - Prohibited approach (mechanical allocation):
     ❌ Fill the same number for the whole film (e.g., all 10s, all 8s, all 7s) — this is a typical agent-laziness bug
     ❌ Randomly cycle numbers for "diversity" without any camera logic (e.g., 5, 7, 11, 9 in rotation but no underlying logic)
     ❌ Two segments with identical content but different durations
   - Self-check red line: the film must have ≥ 3 distinct duration values (this is a result, not a goal), and no single duration value may occupy > 40%. If every segment in the film uses the same number (e.g., 10s), the agent didn't do camera analysis and just filled defaults — must return to Step 3 to reallocate.
   - **Segment count has no target either**: don't set a segment count first and pad duration to fit, and don't set a segment count first and slice content to fit.

## Target Platform Adaptation: Seedance 2.5 / Kling / MINIMAX H3

The "editing intent" this skill outputs must translate losslessly to these three platforms. Translation rules are baked into the deliverable up front; don't leave them for downstream guessing.
**Overall segment-duration principle (2026-08 revision)**: the only global hard constraint is "1-15s per segment." Each platform has its own optimal range, but that's a reference, not a ceiling — the executor can handle specifics flexibly (when over the optimal range: split, switch platform, or downgrade camera complexity — pick one, no forcing).

### Platform Capability Quick-Reference

| Capability | Seedance 2.5 | Kling | MINIMAX H3 |
|---|---|---|---|
| Platform optimal range (soft reference) | 10-15s | 5-10s | 5-10s |
| First/last frame control | ✅ Supports image input | ✅ Supports first frame | ✅ Supports first/last frames |
| Camera-move description | Natural language | Natural language + presets | Natural language |
| Physical consistency | Strong | Medium | Strong |
| Shot-group switching | One shot per segment | One shot per segment | One shot per segment |
| Frame extraction / variable speed | Post-production | Post-production | Post-production |

### Shared Hard Constraints Across All Three (Reflected in Hard Constraints)

- 1-15s segment length is the global cap, not a suggestion
- Intra-segment shot-size evolution ≤ 1 jump
- Subject count ≤ 3 people
- Long-distance camera moves (Drone/Crane/Steadicam) are always downgraded

### Common Prompt Format for All Three (For Downstream AI Generators)

Regardless of platform, write prompts in this order to be translatable:
1. First-frame description (subject position + spatial relationship + light)
2. Shot size + diagonal FOV degrees (not mm — AI responds more stably to FOV)
3. Camera move (with start/end states: MS start → slow dolly in 3s → MCU end)
4. Subject action + duration
5. End-frame state (subject position + action vector + completion)
6. Audio key points (key sound effects / dialogue / silence / BPM)

Three must-reminders for AI generators:
- First frame must be information-rich — no empty shots waiting for subject to enter
- End-frame vector must be precise — this is the cut surface for the editor
- Cross-segment consistency — the same @TAG must have identical wording across segments

### Platform-Specific Tweaks (Mark for Downstream Tool at Delivery)

| Platform | Marker | Tweak |
|---|---|---|
| Seedance 2.5 | 【SD】 | Use natural language to write the action chain; the platform auto-segments |
| Kling | 【KL】 | 5-10s is optimal; >8s recommend downgrading camera complexity or splitting/switching platforms; executor handles flexibly |
| MINIMAX H3 | 【H3】 | Supports first/last-frame constraints; best suited for this skill's cut-point design |

## Workflow

**Workflow overview**: Step 0 Input Health Check → Stage A Rigorous Read → Step 1 Deconstruct-Element Tables → Step 2 Formula Skeleton → Step 3 Segment & Duration Allocation → Step 4 Shot-Group Design → Stage B Rigorous Write → Step 5 Transition Injection → Stage C Rigorous Check (fail → return to B) → Step 6 Deliver the Single XLSX.

### Step 0 · Input Health Check

After reading the script, confirm these six items first. Ask about any missing ones; don't guess for the user:

| Must confirm | Follow-up question if missing |
|---|---|
| Genre | Is this a TVC ad or a film / short film? Decides E-series vs D-series formulas |
| Target total duration | How many seconds/minutes is the final cut? |
| Aspect ratio | 16:9 / 9:16 / 21:9 / 1:1? |
| Distribution platform | Decides hook intensity and rhythm baseline |
| Music | Is there a BPM and key beat-points? If not, follow narrative beats and mark in the table |
| Generation platform | Seedance 2.5 / Kling / MINIMAX H3 / parallel multi-platform? Decides optimal-range references and downgrade strategy |

**Runtime Consistency Check (added 2026-08 revision)**: After receiving the target total duration, first read through the script to see if there's a stated runtime ("this ten minutes," "runtime X minutes," etc.). If `target total duration < script-stated runtime × 95%`, you must ask the user which one governs (usually means the script needs trimming or the target needs raising); only proceed after user confirmation. Never enter creation with conflicting runtime benchmarks.

Brand info, director-style reference, and visual-asset @TAGs are optional. Use them if available; otherwise leave placeholders.
Don't invent brand assets for the user. If brand color, Mnemonic sound effect, or Logo animation are missing, write `[Awaiting client confirmation]` placeholders in the table; don't fabricate your own silver-blue palette.
Low BPM (<90): don't force every segment to align to a single beat. Lo-fi / lyrical music aligns cuts to phrase boundaries (usually 4 or 8 beats per phrase); the "Music Beat" column just records phrase boundaries.

### Stage A — Rigorous Read (READ-CHECK)

Before writing any segment table, you must complete a "Script Element Exhaustive Checklist."
Do not skip this stage and go straight to writing the segment plan.

**Step A1 — Read the script through**
Read the full script word-for-word; no skipping, no scanning, no sampling.
After reading, orally recap in 200-400 words:
- What the story is about (one-sentence main plot)
- The inner motivations of protagonist / antagonist / supporting characters
- Where the emotional curve's high point, low point, and turning point are

Only proceed to A2 after the recap.

**Step A2 — Element enumeration**
List the following elements one by one; each must be locatable in the original script text (script line number or scene/paragraph number works, e.g., P021 or Scene 3):

| Number | Type | Script location | Original excerpt | Type marker |
|---|---|---|---|---|
| F001 | Scene / Environment | P009-P010 | "Steel furnace roars, orange-red molten iron..." | Environment |
| F002 | Character action | P011 | "T-800 half-kneels, the bionic skin of one eye already torn" | Key action |
| F003 | Dialogue | P021 | "John... come here." | Key line |
| F004 | Emotional turn | P145-P146 | T-800 "I now understand why you cry, but it is something I can never do" | Emotional anchor |
| F005 | Object close-up | P158 | Close-up of the rejection letter "From now on severed, never to meet again" | Visual symbol |
| ... | ... | ... | ... | ... |

Type markers must pick one of:
- `[Environment]` scene / space / light / sound environment
- `[Key Action]` plot-advancing action
- `[Key Line]` dialogue that directly affects emotion or information transfer
- `[Emotional Anchor]` turn / eruption / emotional nadir
- `[Visual Symbol]` repeatedly appearing or close-upped prop / symbol
- `[Character Beat]` a character's required active behavior / dialogue

Prohibited omissions (any omission = A2 fails):
- All quote-wrapped dialogue in the script → must have a "Key Line" entry
- All "close-up shot descriptions" in the script (e.g., 【Close-up】, close-up, his face) → must have a "Visual Symbol" or "Key Action" entry
- Character's first and last appearances → must have "Key Action" entries

**Step A3 — Self-check list**
After reading + enumerating, force-check the following; any "no" answer → return to A2 to complete:
- [ ] Does every character have at least one "active behavior / dialogue" listed? (avoid characters becoming reaction boards)
- [ ] Does every emotional turning point have a corresponding "Emotional Anchor" entry?
- [ ] Have all quote-wrapped dialogue in the script been listed as "Key Line"?
- [ ] Have all "close-up shot descriptions" in the script been listed?
- [ ] Are the ending theme landings (e.g., Sarah VO, THE END, subtitles) standalone entries?
- [ ] Are the first and last appearances of each "key prop" standalone entries?
- [ ] Are the first and last appearances of each character standalone entries?

**Step A4 — Lock the element checklist**
The "Script Element Exhaustive Checklist" becomes the strong-validation benchmark for all subsequent stages.
When marking omission/compression in the table, you must reference this checklist's F numbers.

**A5 — Extract the script-stated runtime**
If the script contains any of these phrasings: "X minutes of," "X minutes of climax," "this ten minutes," "runtime X minutes," extract the number X as the script-stated runtime (in seconds); Stage B must satisfy the runtime-match constraint from C.1.5.
If the script does not specify a runtime, mark the script-stated runtime as `-`, **and use the target total duration confirmed in Step 0 as the sole runtime benchmark** (C.1.5 runtime-match item is skipped; C.0 total-duration check proceeds normally).

**Stage A deliverables**:
- "Script Element Exhaustive Checklist" (F001-F0XX, with locations)
- Script-stated runtime (in seconds; fill `-` if not extractable)

This checklist is referenced repeatedly in Stages B and C; it is the sole basis for all subsequent "integrity judgments."

### Step 1 · Script Deconstruction → Element Tables

Using the A2 exhaustive checklist as content baseline, establish @TAGs and appearance descriptions for elements. Produce four tables. These are the sole fact-source referenced by all later segments; once an @TAG is named, the entire table cannot rename it.

**Division of labor with A2 (added 2026-08 revision)**: The A2 exhaustive checklist governs "have plot points landed" (F numbers); this step's element tables govern "what do elements look like, how to maintain cross-segment consistency" (@TAG). The two tables validate each other: every character in the character table must find at least one `[Character Beat]` entry in the A2 checklist, and vice versa.

- **Character table**: `@TAG` / Name / Age / Appearance keywords / Appearance paragraphs / Emotional arc
- **Scene table**: `@TAG` / Location / Time (day/night) / Lighting baseline / Appearance paragraphs
- **Prop & product table**: `@TAG` / Name / Narrative function (MacGuffin? Hero product? Emotional carrier?) / Appearance paragraphs
- **Emotional arc**: draw the whole film's emotion as a polyline over time; mark the highest and lowest points — this determines later rhythm density

TVC additional output: **Brand element table** (Logo / Brand color / Mnemonic sound-visual signature / CTA copy).
Appearance paragraphs are filled with segment numbers (e.g., `S01,S03,S05-S08`, not seconds); fill back after Step 3 segmentation is complete. Leave blank during Step 1.

### Step 2 · Choose Formula, Build Skeleton

Enter the corresponding formula library by `type` (see the "Editing Formula Library" chapter below); pick one main formula + a few local formulas.
- TVC / Ad → E-series (E1-E18)
- Film / Short / Narrative → D-series (D1-D16)

Main formula sets the whole-film skeleton; local formulas handle individual segment groups (chase scene uses D2, Hero Moment uses E7, ending uses E15).
Output: segment skeleton table — each segment's narrative function (Hook / Setup / Conflict / Reveal / Mnemonic / CTA…) and approximate beat distribution.
Write in the table: which formula was chosen, and why it suits this script.

### Step 3 · Segmentation & Duration Allocation

Ground the skeleton into specific seconds. Segment length is not a number game; it's the result of script analysis. Every segment must first read that segment's original script text, identify the rhythm characteristic, then derive the specific seconds. **Segment count has no target** — keep segmenting until content is exhausted; whatever number of segments falls out is the answer.

- Emotional high points → shorten single-segment duration, increase cut frequency (fast cuts build pressure)
- Emotional setup → lengthen single segments, reduce cuts (long shots give breathing room)
- Shot-size ↔ duration mapping: see hard rule #4
- Duration varies by content (see hard rule #6 + C.1.5)
- With BPM, cut points must land on beats; strong beats pair with big action, weak beats pair with reaction shots
- TVC's Hook segment is forced to 1.5-3s
- The 7-8 second rule: viewer attention peaks at 7-8s; core product showcase must fall in the 7-25s window. Note this is a window, not a deadline — emotion-driven (E11) / story-driven (E9) types placing the product at 18-25s is normal, using the preceding seconds to build emotion. The actual red line is: product first appearing after 25s

**Segment-duration decision flow (content-driven, every segment walks through this)**:
1. Read that segment's original script → identify that segment's core rhythm characteristic (single-line dialogue / multi-line dialogue / action climax / emotional silence / long pause / slow-motion / fast-cut / physical process)
2. Determine shot size → look up mapping table for segment-duration range (ELS 6-15s, MS 3-8s, CU 1-3s)
3. Evaluate action / dialogue length → single-line dialogue 1-3s, multi-line dialogue 6-10s, long dialogue 10-15s
4. Look at emotional-curve position → climax compresses short, setup stretches long
5. Reference platform optimal range (Seedance 10-15s / Kling 5-10s / MINIMAX 5-10s) — soft reference, executor handles flexibly
6. Write that segment's specific seconds → this value is determined by the previous 5 steps, not filled in by default
7. Sum-check the whole film → meet target total duration

After allocation, immediately sum-check total duration. If it doesn't match, adjust middle narrative segments; don't touch Hook and CTA.

Segment-duration diversity is a result, not a goal:
- ✓ Correct: each segment reads the script and arrives at different seconds (action climax 3s, emotional silence 12s, single-line dialogue 2s, long dialogue 8s, slow-motion 5s…)
- ✗ Wrong: cycle among 5/7/9/11 for "diversity" without any camera logic
- ✗ Wrong: uniform 10s across the whole film (agent skipped camera analysis and filled by default)

Self-check red line (prevent agent laziness): the film must have ≥ 3 distinct duration values (result, not goal), and no single duration value may exceed 40%. If every segment in the film uses the same number (e.g., 10s), the agent didn't do camera analysis and just filled defaults — must return to Step 3 to reallocate.

### Step 4 · Intra-Segment Shot-Group Design

Each segment is the smallest unit of AI generation, but segments can have shot groups (push, pan, zoom creating shot-size changes).
Determine for each segment:
- Shot size (8 levels, see "Camera Grammar" chapter below)
- Camera move (12 types, mark start/end states: e.g., "MS start → slow push in → MCU end")
- Shot-group configuration: single fixed shot, or intra-segment shot-size evolution
- First-frame state: AI-generated first frame must be information-rich; no empty shots waiting for subject to enter
- End-frame state: action-vector direction, subject position — this is the interface for the next segment

Common intra-segment configuration templates see "Intra-Segment Shot-Group Configurations" below.

### Stage B — Rigorous Write (WRITE)

Note: This stage's constraints cover the entire creation process of Steps 2-5; formal validation runs in Stage C.

**B.1 New required table fields**
On top of the original segment-master structure, add 3 columns (if a same-name column already exists, reuse it; don't duplicate):

| New column | Position | Filling rule |
|---|---|---|
| Script-Element Correspondence | Right after "Original Script Paragraph Reference" column | Fill F001/F002 (corresponding to "Element Exhaustive Checklist" number); one-to-many write F001+F003; fill `-` if no correspondence |
| Director Omission/Compression Reason | Right after "Script-Element Correspondence" column | No omission → fill `[Fully landed]`; omission/compression → mandatory, format see B.2 |
| Integrity Self-Check | Before "Notes" column (second-to-last) | Write `✓` or `⚠ Missing F0XX:…` |

**B.2 Standard format for Director Omission/Compression Reason**
Vague reasons like "not important" or "rhythm needs" are prohibited. You must use one of the following specific reason types:
Format: `[Type:Specific director logic:Impact scope]`
Allowed "Types" enumeration:
- `[Director Omission:A certain director's style would leave this line silent:Only that standalone line, doesn't affect surrounding logic]`
- `[Director Compression:Under commercial-short length constraints, this character's secondary beats are merged into a reaction shot:Only X character S0X segment]`
- `[Director Rewrite:A certain director's style requires this line's tone be adjusted to ...:Equivalent to script P0XX, emotion consistent]`
- `[Director Visualization:This dialogue has been equivalently expressed in S0X visual content, no need for independent dialogue segment:S0X visual already contains it]`
- `[Director Merge:Treat F0XX and F0YY in the same segment due to compact narrative rhythm:Still preserves all emotional information]`
- `[Director Second-Creation:A certain director's style transfers this character's beat to another character:Only X character F0XX, already completed in S0Y by Y character]`

Anti-examples (prohibited): ✗ "not important" ✗ "rhythm needs" ✗ "for length" ✗ "(none)" ✗ "secondary beat" ✗ any phrase lacking specific director logic

**B.3 Mandatory constraints during creation**
For each segment written, you must do one of two things:
- Fully land: put the script element into that segment's visual / dialogue / action description
- Have a reason to omit/compress: write in the "Director Omission/Compression Reason" column, reference F number + director-style logic

B.3.1 Character-beat-balance mandatory constraint
- Any character with ≥ 3 dialogue lines or active behaviors in the script must have at least 1 segment as the protagonist in XLSX
- Supporting-character beats cannot all be compressed into "reaction shots" — must have ≥ 1 independent action or dialogue segment
- Any character reduced to a reaction board triggers a C.1.2 failure in Stage C

B.3.2 Runtime-match mandatory constraint
- Confirm script-stated runtime before creation (output of Stage A)
- All XLSX segments' total duration must be ≥ script-stated runtime × 95%
- If < 95%, must extend segments until satisfied; padding without meaning to hit duration is prohibited
- When the script has no stated runtime, use target total duration as sole benchmark (total duration = target total duration suffices)

B.3.3 Key-dialogue mandatory constraint
- All quote-wrapped dialogue in the script must either appear fully in the "Actor Dialogue" column or have a clear marker in the "Director Omission/Compression Reason" column
- Two-column division of labor: "Original Script Paragraph Reference" column = 100% verbatim (dialogue's source of truth); "Actor Dialogue" column = actual final-cut dialogue, verbatim preferred; after "Director Rewrite" marker, allowed to have ≥ 80% literal overlap or synonymous rephrasing
- Emotional-anchor monologue (e.g., "I now understand why you cry") cannot be deleted in whole on the grounds of "visuals already expressed"

B.3.4 Key-action mandatory constraint
- All "he/she did X" key actions in the script must either appear in the "Visual Content" column or have a marker in the "Director Omission/Compression Reason" column
- Visual symbols (repeatedly close-upped props, like the rejection letter) must be preserved via a close-up in at least 1 segment

**B.4 Creation order**
1. First decide item-by-item based on the "Element Exhaustive Checklist" output of Stage A: land / omit / compress
   - Land: reflect in that segment's visual/dialogue/action description
   - Omit: write in "Director Omission/Compression Reason" column, reference F number
   - Compress: same as above, but specify where compressed to (which S segment)
2. Then organize segments by segment group; emotional curve consistent with script
3. Finally fill fields, supplement full elaboration, adjust duration
4. After completing each segment, immediately write ✓ or ⚠ in the "Integrity Self-Check" column

**B.5 Intermediate checkpoints during creation**
After completing each 1-2 segment groups, immediately do an "intermediate check":
- Have you used at least 1 independent segment for each character?
- Has cumulative duration reached script-stated runtime × 30% (or target total duration × 30% if no stated runtime)?

If intermediate check fails, correct early; don't discover at the end.

**Stage B deliverables**:
- Segment master (with 3 new columns)
- Character / Scene / Prop & product tables / Segment-group overview
- Each segment's "Integrity Self-Check" column filled with ✓ / ⚠

### Step 5 · Inter-Segment Transition Constraint Injection

This step is the technical core of this skill, and also the easiest to slack off.
Check adjacent segments in pairs; for each seam, write:
- Cut type: Hard Cut / Match Cut / Jump Cut / SMASH CUT / WHIP CUT / Fade / L-Cut / J-Cut / Hidden Cut
- Matching element: specific to "what is it latching onto" — action vector, gaze direction, geometric shape, light-shadow boundary, color, sound
- Continuity validation: pass the "Seven Continuity Iron Rules" below

The three-line detailed parameters for each seam (previous-segment end-frame constraint / next-segment first-frame constraint / cut-point + axis + audio) ultimately land in the deliverable XLSX's **Sheet6 Inter-Segment Transition Table** (column definitions in Delivery Specs). High-frequency transition techniques and writing examples all live in the "Continuity & Transitions" chapter below.

### Stage C — Rigorous Check (VERIFY-LOOP)

After writing all segments and transitions, before delivery, the self-check list must be executed. Any item failing must return to Stage B for rewriting, then re-enter C until all pass. **Only when all of C passes may Step 6 delivery proceed.**

**C.0 Segment-duration hard validation (run this first)**
⚠️ This item failing → entire delivery voided; return to B and re-segment immediately; no exceptions
- [ ] Each segment's duration ∈ [1, 15] seconds closed interval (integer or one decimal; cannot exceed 15)
- [ ] No segment ≥ 16 seconds — finding any voids delivery
- [ ] No segment = 0 or < 1 second — single segment cannot be shorter than 1s
- [ ] Total film duration = target total duration (sum error ≤ ±0.5s)
- [ ] Duration-kind count ≥ 3; no single duration ratio ≥ 40% (see C.1.5)
- [ ] Duration reasonableness: each segment's seconds can find a corresponding reason in "Visual Content" / "Actor Dialogue" / "Camera Move" / "Shot Size"

Why this is first: duration errors are the easiest bug for agents to slack on (filling 30s/45s/60s to hit total). Once this item fails, all subsequent checks are meaningless; must return to B immediately and re-segment.

**C.1 Integrity self-check (all items must pass)**

C.1.1 Element-checklist coverage
- [ ] Does every item F in the "Element Exhaustive Checklist" have a destination in XLSX? (fully landed / explicitly marked omitted)
- [ ] Count of F numbers without a destination = 0 (allowed 0, not allowed > 0)
- [ ] Do all marked omission/compression reasons reference correct F numbers and conform to B.2 format?

C.1.2 Character-beat balance
- [ ] Main characters (appearance ≥ 10 times) have appearance count ≥ script original appearance × 90%
- [ ] Supporting characters (appearance 3-9 times) have at least 1 independent action / dialogue segment; cannot all be reaction shots
- [ ] Each character's emotional arc matches what's marked in the "Character Table — Emotional Arc" column

C.1.3 Dialogue verbatim landing
- [ ] All quote-wrapped dialogue in the script either appears fully in the "Actor Dialogue" column or has a clear marker in the "Director Omission/Compression Reason" column
- [ ] "Fully appeared" standard: verbatim match with the "Original Script Paragraph Reference" column; "Director Rewrite"-marked items must have ≥ 80% literal overlap or synonymous rephrasing
- [ ] Emotional-anchor monologues (e.g., T-800 "I now understand...") cannot be deleted in whole on the grounds of "visuals already expressed"

C.1.4 Key-action completeness
- [ ] All "he/she did X" key actions in the script either appear in the "Visual Content" column or have markers in the "Director Omission/Compression Reason" column
- [ ] Visual symbols (repeatedly close-upped props) appear in close-up in at least 1 segment
- [ ] Characters' first and last appearances have corresponding segments in XLSX

C.1.5 Runtime match + duration reasonableness (strong constraint)

Runtime match:
- [ ] XLSX total duration ≥ script-stated runtime × 95% (if Stage A already extracted a script-stated runtime; skip this row if not extracted)
- [ ] Segment-group overview's "Sum Verification" column: each segment group's sum equals that group's duration subtotal, and each group's subtotal sum = total duration
- [ ] When not satisfied, must extend segments until satisfied (return to Stage B)

Duration reasonableness (content-driven, prevents agents from filling every segment with the same value to slack off):
⚠️ Core principle: segment duration is the result of script analysis, not a number game. Each segment's duration must be reasonably derived from that segment's specific plot content, camera design, and editing rhythm. Diversity is a result, not a purpose — agents should not randomly allocate numbers for the sake of diversity.
- [ ] Each segment's duration has specific basis: each segment's seconds can find a corresponding reason in "Visual Content" / "Actor Dialogue" / "Camera Move" / "Shot Size" / "Emotional Intensity" (not by feel)
- [ ] Uniform whole-film duration prohibited: the film cannot use the same duration value for every segment (e.g., all 10s, all 8s). This is a typical agent-skipped-camera-analysis bug
- [ ] Mechanical rotation prohibited: shouldn't rotate among fixed numbers for "diversity" (e.g., 5/7/9/11 rotation with no camera logic)
- [ ] Whole-film duration-value count ≥ 3 (this is a result, not a goal)
- [ ] No single duration value exceeds 40%
- [ ] Duration reasonableness self-check table:

| Shot size / Rhythm / Content | Recommended segment duration | Typical scene |
|---|---|---|
| Extreme long shot / long shot (ELS/LS) | 6-15s | Environment establishing, space revealing |
| Full shot (FS) | 4-10s | Group staging |
| Medium shot / medium close-up (MS/MCU) | 3-8s | Dialogue, action, narrative subject |
| Close-up / extreme close-up (CU/ECU) | 1-3s | Reaction, emotional focus, action climax |
| Extreme close-up (XECU) | 1-3s | Detail, expression close-up, tense pressure |
| High-density dialogue / single-line dialogue | 1-3s | Length of a single-line dialogue "sentence" |
| Slow-motion / Speed Ramp segment | 2-6s | Climax, action freeze-frame |
| Long silence / environmental rendering | 6-15s | Emotional silence, rhythm breathing |
| Action climax / fight segment | 1-3s | High-frequency cut shots |
| Transition / Setup / Bridge | 2-5s | Segment transition |

Segment duration is the result of script analysis, not a default parameter. Each segment's duration must be determined by: that segment's shot size (ELS long, CU short), that segment's action / dialogue length (single-line dialogue 1-3s, long dialogue 6-10s), that segment's emotional density (high-cliff segments compress short, setup segments stretch), that segment's rhythm position (segment opening 3-5s, mid-climax 1-3s, ending 5-10s), and platform optimal range (soft reference). Don't pick a segment duration first and then fill content.
Violation handling: any single duration-value ratio ≥ 40%, or whole-film duration-kind count < 3 → C.1.5 fails → return to Stage B to reallocate each segment's duration.

C.1.6 Segment transitions
- [ ] Each S segment's "Transition Type" and "Cut-Point" columns are non-empty
- [ ] Adjacent segments' end-frame state → next segment's first-frame state have visual or emotional continuity
- [ ] Each segment group (G1…Gn)'s emotional positioning matches the script emotional curve (no emotional break)
- [ ] Sheet6 Inter-Segment Transition Table covers all adjacent-segment seams, none missed

C.1.7 Field completeness + XLSX column-alignment validation (strong constraint)

Field completeness:
- [ ] Each row of the Segment Master has all fields filled (original columns + 3 new columns); required columns must have values; optional columns without content fill `[None]`; "Director Omission/Compression Reason" column without omission fills `[Fully landed]`
- [ ] Character, Scene, and Prop tables' "Detailed Appearance Description" column is non-empty
- [ ] Segment-group overview's "Sum Verification" column matches the Segment Master duration
- [ ] "Integrity Self-Check" column is all ✓ (any ⚠ means that segment fails; return to B to fix)

XLSX column-alignment strong validation (prevent field-shift bugs):
XLSX is this skill's sole deliverable; column-shift is a fatal readability bug. Must run these hard validations:
- [ ] Row-count validation: Segment Master Sheet1 total row count = header row + segment count (N segments → N+1 rows, including header)
- [ ] Column-count validation: Sheet1 column count = header field count 29. Any row's column count ≠ 29 → serious violation, must fix
- [ ] Cell-value type validation: each column's values are uniform type —
  - "Segment #" column must all be `S\d{2,3}([a-z])?` format
  - "Timecode" column must all be `mm:ss-mm:ss` format (total duration over 60 minutes may use `hh:mm:ss-hh:mm:ss`)
  - "Duration (s)" column must all be numbers (no text like "ten seconds")
  - "Emotional Intensity" column must all be 1-10 integers
  - "AI Generation Difficulty" column must all be one of `⭐/⭐⭐/⭐⭐⭐` (not `★` or other symbols)
  - "Generation Platform" column must all be one or a combination of `【SD】/【KL】/【H3】` (not `[SD][H3]` without Chinese square brackets)
  - "Actor Dialogue" column allows `[None]` or dialogue text
  - Any column mixing in another column's values = serious violation
- [ ] No leftover newline characters: naked newline `\n` prohibited inside cells. Multi-line content must use `。` `；` for sentence breaks or spaces. All segments must be single-line strings
- [ ] No empty cells: placeholders follow the rule above (`[None]` / `[Fully landed]` / `[Awaiting client confirmation]`)
- [ ] Cross-sheet consistency: @TAGs in Character Sheet2, Scene Sheet3, Prop Sheet4, Brand-Element Sheet5 must be findable in Segment Master Sheet1's "Scene TAG" / "Appearance Elements" columns. Any @TAG not in Sheet1 = orphan reference → serious violation

Violation handling: any column shift, any cell containing newline, any @TAG orphan → C.1.7 fails → must return to Stage B to fix; using excuses like "shouldn't affect readability" to force-deliver is prohibited.

C.1.8 Whole-script comparison (hard constraint preventing content loss)
⚠️ This item is this skill's most important bug defense — when agents slack, the most common error is "after finishing segmentation forgetting to compare against the script again," causing partial plot nodes to be lost. Real-test case: 18 segments covered 77 of the script's 92 key plot points, coverage rate 83.7% — 15 plot points neither landed nor marked omitted.

Self-check rules (mandatory, every C round):
- [ ] Whole-script comparison: reopen the original script read in Stage A; compare scene-by-scene, dialogue-by-dialogue, action-by-action, visual-symbol-by-visual-symbol against XLSX row by row
  - Comparison items: every scene, every character action, every line of dialogue, every visual symbol, every emotional turning point
  - Tools: can print script + XLSX side-by-side and manually tick line by line, or use a script to calculate coverage
- [ ] Element-coverage calculation: list all key plot points N in the script; count of landed items M in XLSX; coverage rate = M/N × 100%
  - Coverage rate must be ≥ 95% (plot points neither landed nor marked omitted ≤ 5%)
  - Coverage rate < 95% → C.1.8 fails → return to B to complete missing plot points; using "omission/compression reasons" to fudge is prohibited
- [ ] Missing-plot-point handling: only one of two options:
  ① Add back to XLSX (return to Stage B; add segment or merge into existing segment)
  ② Explicitly mark "Director Omission" + reference F number + specific reason (vague reasons like "not important" or "rhythm needs" prohibited)
- [ ] Vague-reason detection: scan "Director Omission/Compression Reason" column; any reason "not containing specific director logic" → that entry voided, must add specific reason
- [ ] Vague-reason blacklist: `not important`, `rhythm needs`, `for length`, `simplified`, `omitted details`, `cannot be filmed`, `unrelated to main plot`, `repetitive`, `known information`, etc., all violations
- [ ] This item is independent of C.1.1: C.1.1 checks "is F number filled," C.1.8 checks "is the plot point itself addressed." Both must pass.

Violation handling: coverage < 95% or vague reasons exist → C.1.8 fails → return to Stage B; reopen the original script for full re-read; complete each missing plot point; proceeding to C.5 / delivery is prohibited.

**C.2 Failure-handling rules**
If any Stage C item fails (C.0 + C.1.1 / C.1.2 / C.1.3 / C.1.4 / C.1.5 / C.1.6 / C.1.7 / C.1.8 — nine items total):
- Output `⚠ Failed item: [C.1.X] description`
- Return to Stage B to modify the corresponding segment or fill new columns (when C.1.6 transition fails, sync-revise Step 5's seam design)
- If C.1.8 (whole-script comparison) fails, must first reopen the original script and compare scene-by-scene, dialogue-by-dialogue, action-by-action, visual-symbol-by-visual-symbol against XLSX; complete missing items
- After modification, re-enter Stage C self-check (start from C.0)
- Loop until all pass

Forcing delivery when C fails is prohibited. Using commitment phrases like "we'll optimize later" to bypass C is prohibited. Using vague reasons to fudge C.1.1 (coverage check) is prohibited — vague-reason blacklist in C.1.8.

**C.3 Delivery list after passing (strong constraint: sole deliverable = 1 XLSX)**
After C is all ✓, generate only 1 file:

```
{ProjectName}_SegmentGenerationPlan.xlsx
└── Sole deliverable, Sheet structure as follows:
    ├── Sheet1 · Segment Master (frozen header + Full Segment Elaboration column)
    ├── Sheet2 · Character Sheet
    ├── Sheet3 · Scene Sheet
    ├── Sheet4 · Prop & Product Sheet
    ├── Sheet5 · Brand-Element Sheet (TVC only; non-TVC keeps this sheet filled with [None])
    ├── Sheet6 · Inter-Segment Transition Sheet (one row per seam; includes frame position and post-production notes for the editor)
    └── Sheet7 · Segment-Group Overview (top: editing-plan explanation + content-integrity statement)
```

No other files are allowed to be delivered, including but not limited to:
❌ `{ProjectName}_SegmentGenerationPlan.csv`　❌ `{ProjectName}_SegmentGenerationPlan.md`　❌ `ScriptElementExhaustiveChecklist.md`　❌ `IntegritySelfCheckReport.md`　❌ `SegmentTransitionTable.md`　❌ any other intermediate file

Reason: This skill's "editing intent + polished elaboration + element detailed appearance description + cross-segment consistency requirements" is a tightly coupled content set — once split across multiple files, the structured cross-references between Sheets (XLSX embedded hyperlinks, cross-sheet formulas, frozen headers) are lost. Generating multiple files is a bug, not a feature.
If downstream requires CSV, open XLSX and save as CSV directly (Sheet1 = main table); the skill doesn't need to generate it separately.

**C.3.1 Content-Integrity Statement (written at top of Sheet7 Segment-Group Overview)**

```
Content-Integrity Statement:
Script element enumeration totals X items, of which Y are fully landed, Z explicitly omitted, W explicitly compressed.
Omission/compression details: [F00X: Type+Reason], [F00Y: Type+Reason]
Runtime match: script-stated X seconds (or "unstated, using target total duration as benchmark"), XLSX actual Y seconds, match ratio Z%.
Self-check list C.0 + C.1.1–C.1.8 nine items all ✓.
Duration diversity: whole film N segments, M distinct duration values (≥3), no single duration ratio ≥ 40%.
XLSX column alignment: all N rows' field counts equal header field count 29. If any row's field count ≠ 29, this item fails.
```

**C.5 Loop termination conditions**
All the following conditions must hold for the loop to terminate:
- C.0 + C.1 nine items all ✓
- C.1.5 duration-diversity passes: whole-film duration-kind count ≥ 3, no single duration ratio ≥ 40%
- C.1.7 column-alignment validation passes: all N rows' field count = 29, no cell newline, no @TAG orphan
- Integrity statement written at Sheet7 top
- Sole deliverable: 1 XLSX generated (no markdown/csv/intermediate files generated)
- No empty fields (per placeholders rule: `[None]` / `[Fully landed]` / `[Awaiting client confirmation]`)

Any unsatisfied → continue loop.

**Stage C deliverables**:
- Validation results (evidence of nine items all ✓ merged into Sheet7 Segment-Group Overview; no standalone file)
- "Content-Integrity Statement" (written at Sheet7 top; final external statement before delivery)

### Step 6 · Delivery and Self-Check

Only execute after Stage C nine items all pass. Produce the sole file (name with project name):
`{ProjectName}_SegmentGenerationPlan.xlsx` — multi-Sheet delivery. Sheet1 Segment Master (frozen header + Full Segment Elaboration column), Sheet2-5 Element Sheets (with Detailed Appearance Description column), Sheet6 Inter-Segment Transition Sheet, Sheet7 Segment-Group Overview (with editing-plan explanation + content-integrity statement).
Table field definitions, Sheet structure, and Detailed Appearance Description column writing see the "Delivery Specs" chapter below.

### Three-Stage Relationship Summary

```
Stage A output → "Element Exhaustive Checklist" (benchmark)
    ↓
Stage B reference → each segment marks F number / omission reason
    ↓
Stage C validation → all ✓ then deliver; otherwise return to B
```
A is the "benchmark," B is the "creation," C is the "audit."
Any stage failing → return to the previous stage or redo that stage. This is closed-loop engineering, not a one-shot flow.

### Pre-Delivery Item-by-Item Self-Check, No Skipping:

- [ ] Each segment's duration is within 1-15s
- [ ] Sum of all segment durations = target total duration (write out the math)
- [ ] Every seam has cut type + matching element; none missing (Sheet6 fully covered)
- [ ] No adjacent segments share the same shot size and angle
- [ ] All @TAGs are defined in Element Sheets; no orphan references
- [ ] Each segment has first-frame state and end-frame state
- [ ] Emotional high points indeed have denser rhythm than setup segments
- [ ] TVC: Hook ≤ 3s; product first appearance falls within 7-25s window; ending has Logo/Mnemonic/CTA
- [ ] Film: three-act node positions match the selected formula's ratios
- [ ] Generation platform markers correct (【SD】/【KL】/【H3】); high-difficulty segments have downgrade plans
- [ ] Each segment's "Actor Dialogue" and "Original Script Paragraph Reference" columns are filled; reference column verbatim from script
- [ ] "Full Segment Elaboration" column has self-checked against forbidden list; no segment # / field name / AI difficulty / platform / @TAG / separator leftovers

If self-check fails, go back and fix; don't deliver a table with TODOs.

## Editing Formula Library

Used in Step 2. Main formula sets the whole-film skeleton; local formulas solve individual segment groups.
"Segment group" = a set of 1+ consecutive segments sharing the same narrative function (e.g., "Hero Moment group" = S04-S06).
When selecting formulas, write in Sheet7's editing-plan explanation: which was selected, and why this script fits it.

⚠ **Segment-count statement (2026-08 revision)**: All "Segment 1/Segment 2…" in this formula library are **structural-beat examples, not segment-count requirements**. Actual segment count is naturally generated by content (total duration ÷ each segment's content-driven duration); no upper or lower limit.

### First Use This Table to Pick the Main Formula (Don't Read the Whole Document)

Pick by script's core driver; one row decides:

| Script core driver | Main formula | Typical signs |
|---|---|---|
| Tells a complete story with a turn | E9 Story type | Script has clear character arc and Twist |
| Emotion-driven, product as emotional outlet | E11 Emotion type | Script heavy on atmosphere and empathy, product appears late |
| Has clear user pain-point to solve | E2 PAS | Script's first half is "creating discomfort" |
| Show before/after difference | E3 BAB / E18 Comparison type | Script has clear before/after two states |
| Demonstrate how to use the product | E10 Demonstration type | Script's core is the operating process |
| Sell the product's own quality | E7 Hero Moment-led | Script has almost no character story |
| Celebrity is the biggest selling point | E13 Celebrity endorsement | Script revolves around one person |
| Music / rhythm is the skeleton | E8 Cut on Beat | Script marks BPM and has strong rhythm |
| None obvious / not sure | E4 30s golden split | Universal skeleton, safe choice |

Film/Short: long-form narrative default to D1 three-act; single-scene pick by type directly (D2 chase / D3 fight / D4 emotion / D5 suspense).

### After Main Formula Is Set, Layer These Local Formulas As Needed

| Position | Layer |
|---|---|
| Opening segment (TVC must) | E16 First-3s Hook |
| Product first-appearance segment | E7 Hero Moment |
| Ending beat | E15 Brand Ending |
| Whole-film tonality (by category) | E14 Category-specific |
| With BPM (constrains all cut points) | E8 Cut on Beat |

Read only the sections you pick; don't read the whole library.

### When Main Formulas Conflict

When the main formula's time allocation clashes with TVC hard constraints (most common: E11/E9 places the product at 18-25s, but you're worried about violating the 7-8s rule):
Follow the main formula, but you must satisfy two bottom lines —
- Product first appearance not later than 25s
- At 7-8s there must be a "core event" carrying attention peak (doesn't have to be product; can be emotional turn, suspense throw, key action)

Write this trade-off in Sheet7's "Editing-Plan Explanation"; don't deviate silently.

### D-Series · Feature Film / Short / Narrative (D1-D16)

Quick-reference table (recommended segment duration is range reference; segment count has no requirement):

| Formula | One-liner | Recommended duration | Key techniques |
|---|---|---|---|
| D1 | Classic three-act | Per three-act ratios | Plot Points + rhythm curve |
| D2 | Adrenaline chase | 1-3s | Wide + fast cuts + slow-mo |
| D3 | Combat fight | 3-5s | Round-based / one-hit kill / slow-mo |
| D4 | Emotion scene | 10-15s | Long Take + Insert + Reaction |
| D5 | Suspense thriller | 5-10s | MacGuffin + viewpoint offset |
| D6 | Montage | 1-2s | Short cuts + music-driven |
| D7 | Transition | Seam | Match / Fade / Jump / Whip |
| D8 | Ensemble multi-line | 5-10s | Multi-line parallel + convergence |
| D9 | Epic war | 5-10s | Extreme long shot + close-up + reaction |
| D10 | Director signature | Style-dependent | See style library |
| D11 | Cold / hot opening | 5-10s | In Medias Res vs Linear |
| D12 | Flash-forward / flashback | 5-15s | Visual cue markers |
| D13 | Climax moment | 5-15s | Building → Pause → Payoff |
| D14 | Artsy long-take | 10-15s | In-camera time replaces editing |
| D15 | Film noir | 5-10s | High-contrast shadow + flashback |
| D16 | Ensemble disaster | 5-10s | Multi-viewpoint + Hero slow-mo |

**D1 Classic Three-Act**
Structure: Setup 0-25% → Conflict 25-75% → Resolution 75-100% (**allocated by total-duration ratios**, regardless of whether total duration is 10 minutes or 90 minutes).
Key nodes:
- Plot Point 1 (25%): enter the new world / accept the call
- Midpoint (50%): biggest reversal / false victory / false defeat
- Plot Point 2 (75%): lose everything

Rhythm curve: slow → fast → slow. Setup slow-paves, Conflict accelerates, final segment peaks.
Cases: *Forrest Gump* feather opening → life parkour → mother's farewell; *The Shawshank Redemption*; *The Godfather* family meeting → rise of power → family cleansing.
Segmentation method (2026-08 revision): first split the three acts into three segment groups by ratio; within an act, split by scene; each scene further splits into 1-15s segments. **Segment count has no requirement** — a 90-minute feature and a 10-minute short follow the same flow; segment count is naturally determined by total duration and content density. Note: each act or each scene is not "one segment" — any content >15s must continue to be subdivided.

**D2 Adrenaline Chase**
Rhythm: regular segment 1-3s; when faster rhythm needed, **cannot break the 1s lower bound**, use frame extraction, variable speed, Speed Ramp in post-production to create denser psychological cut points (these are post-production instructions to the editor, written into the "Special Effects" column).
Three stages (beat examples):
- Establish space (wide tracking, 3-5s) — where the subject is, where obstacles are, where exits are
- Accelerate escalation (cut-on-action + shake, 1-2s/segment) — multiple obstacles, multiple viewpoints, reaction shots interspersed
- Turning collision (slow-mo contrast, 1-2s) — key collision slow-motion + result close-up

Cases: *The Bourne Identity* handheld rescue-style editing; *John Wick* long-take + gunfight cool palette; *Mad Max: Fury Road* high-saturation high-speed editing.
AI application: 1-3s per segment. Force whole-segment center composition (see "High-Dynamic Segment Special Rules" below). Faster impact feel via frame extraction, not segment shortening.

**D3 Combat Fight**
Three style branches:
- A. Round-based (*The Matrix* Neo vs Smith) — each round clearly cuts, establish→clash→reaction, each round 3-5s, round count determined by fight content; pre-establish standoff segment 5-10s, post-decisive+reaction segment.
- B. One-hit kill (*John Wick*) — no rounds, sudden appearance → one hit. Long take + sudden fast cut. After establishing standoff, one-hit segment 10-15s slow-motion, then result close-up + reaction.
- C. Slow-motion martial arts (*The Grandmaster*, *Kill Bill*) — bullet-time aesthetic. Establish wide 3-5s, slow-mo clash 5s/segment, result + reaction ending.

Other references: *The Raid* fast-cut combat; *Oldboy* corridor long-take.
AI application: 3-5s per segment; impact strengthening via frame extraction (Special Effects column), don't break the 1s lower bound.

**D4 Emotion Scene**
Core technique: Long Take + Insert combination. Reaction shots win editing awards (industry iron rule). Silence + micro-expressions.
Camera structure: MS subject → Insert detail → CU expression → Reaction other → Silence
Cases: *Before Sunrise* long-dialogue shots; *Manchester by the Sea* reaction shots 3-5s; *In the Mood for Love* slow-motion slow rhythm.
Segmentation beats: Establish MS → long dialogue (multi-segment possible) → reaction CU → silent micro-expression.
AI application: 10-15s per segment (near upper limit). Key segments use CU + Insert. Silent segments use Slow Push-In. Note: Kling/MINIMAX optimal range ≤10s, beyond can split or switch to Seedance, executor handles flexibly.

**D5 Suspense Thriller (Hitchcock School)**
Core: MacGuffin first (let audience know where the danger is) + viewpoint offset (audience knows before the character) + static tension (avoid shake editing).
Camera structure: Establishing environment → Subject unaware → Threat close-up → Reaction subject response → Silence → Cut to Black
Cases: *Psycho* shower scene 77 cuts averaging 1.2s/shot; *Rear Window* viewpoint offset; *Vertigo* dolly-zoom vertigo; *Se7en* slow reveal.
Segmentation beats: Establish + unaware (10-20s) → threat reveal + reaction → tension escalation (1-2s fast-cut segment group) → reveal + silence.

**D6 Montage (Three Types)**
- A Time compression (training / growing up / years): 1-2s short-segment sequence + music-driven. Case *Rocky* training segment.
- B Parallel montage (cross-cutting): Line A 5-10s → Line B 5-10s → alternate → converge. Case *The Godfather* baptism + cleansing.
- C Repetitive montage (symbolic repetition): same element repeatedly appearing across different scenes forming a visual anchor. Case *Fight Club*.

AI application: Time-compression 1-2s per segment; parallel 5-10s per segment alternating; repetitive swap scenes but preserve same element (@TAG consistent across segments).

**D7 Transitions**
Transitions are seams, not standalone segments. Types see "Continuity & Transitions" below.
Match Cut: shape/action/light/direction matching. *2001: A Space Odyssey* bone-satellite; *Oldboy* corridor
Fade: farewell/death/memory/time jump
Jump Cut: time compression / MTV rhythm / psychological state
SMASH CUT: sudden hard cut creating shock
WHIP CUT: Whip Pan + Cut, energy eruption

**D8 Ensemble Multi-Line**
Structure: 2-4 lines parallel → final convergence.
Cases: *Crash* racial ensemble; *Ocean's Eleven* team assembly; *Pulp Fiction* chapter structure; *Inception* multi-layer dream.
Segmentation beats: establish each line → each line advances alternately (each line 5-10s) → convergence segment uses long-take or reaction shots.

**D9 Epic War**
Structure: extreme long shot establishing space → close-up details → reaction character emotion → extreme long shot result
Cases: *Saving Private Ryan* Omaha Beach handheld + fast cuts; *Kingdom of Heaven* siege; *The Lord of the Rings* Helm's Deep ensemble staging; *1917* one-take.
Segmentation beats: extreme long shot establishing (Drone usable, 5-10s) → combat details each 5-10s → character reaction CU → extreme long shot result.

**D10 Director-Signature Editing Styles**

| Director | Style | Key techniques | Representative works |
|---|---|---|---|
| David Fincher | Precise dark tone | Sound-picture counterpoint + strong pre-section slow setup + multi-angle same-scene repeated cuts (*The Social Network* opening) | Se7en / Fight Club / The Social Network |
| Christopher Nolan | Time distortion | IMAX splicing + forward-reverse time cross-cutting + cross-time-layer parallel editing (editor Lee Smith) | The Dark Knight / Inception / Dunkirk |
| Denis Villeneuve | Epic composition | Long take + extreme minimalist editing | Blade Runner 2049 / Arrival / Dune |
| Quentin Tarantino | Chapter structure | Long dialogue + extreme violence contrast | Pulp Fiction / Kill Bill |
| Wong Kar-wai | Frame-extraction slow-mo | High-saturation color + jump cuts | In the Mood for Love / The Grandmaster / Chungking Express |
| Stanley Kubrick | Symmetrical gaze | Symmetrical composition + one-take scenes | 2001 / The Shining / A Clockwork Orange |
| Paul Greengrass | Handheld shake | Rescue-style editing (editor Christopher Rouse) | The Bourne Identity / Captain Phillips |
| Zack Snyder | Speed distortion | 300% speed + slow-mo heroes | 300 / Watchmen |
| Wes Anderson | Symmetrical minimalism | Chapter subtitles + flat composition | The Grand Budapest Hotel / Isle of Dogs |
| Akira Kurosawa | Axis movement | Jump cuts + ensemble staging + multi-cam telephoto compression | Seven Samurai / Rashomon |
| Bong Joon-ho | Genre mashup | Class metaphor + rhythm contrast | Parasite / Snowpiercer |
| Terrence Malick | Natural light | Voiceover + long take + poetic | The Tree of Life / The Thin Red Line |
| David Lynch | Surreal | Sound-picture offset + dreamlike feel | Mulholland Drive / Twin Peaks |
| Alfonso Cuarón | One-take | Long Take + 360° staging | Children of Men / Roma / Gravity |
| Steven Spielberg | Emotion staging | Object Wipe + amazed-face push-in (slow push to upward close-up) + in-camera long-take staging (editor Michael Kahn) | Schindler's List / Saving Private Ryan / Jaws / E.T. |
| Martin Scorsese | Music and obsession | Freeze voiceover + music-driven fast cuts + performance-first (editor Thelma Schoonmaker) | Goodfellas / Taxi Driver / Raging Bull / The Wolf of Wall Street |
| Ridley Scott | Atmospheric worldview | Smoke backlight + parallel editing + microscopic viewpoint within grand scenes | Blade Runner / Alien / Gladiator |
| Michael Mann | Digital realism | Available-light night scenes + music montage + urban space | Collateral / Heat / Miami Vice |
| Ang Lee | Restrained silence | Geometric composition hiding emotion + silence + genre versatility | Crouching Tiger, Hidden Dragon / Brokeback Mountain / Life of Pi |
| Edgar Wright | Comedy beats | Crash Zoom + whip-pan hit-point + sound-effect hit-point fast cuts | Shaun of the Dead / Hot Fuzz / Baby Driver |
| Damien Chazelle | Drum-beat editing | Beat-equals-cut-point + close-up alternation acceleration + silence eruption | Whiplash / La La Land |
| Alejandro G. Iñárritu | Immersive long-take | Hidden-cut pseudo-one-take + continuous sound field | Birdman / The Revenant |

Usage: pick 1-2 as the whole-film main style; segments can borrow individual techniques.

**D11 Cold Opening vs Hot Opening**
Cold opening (In Medias Res): climax fragment (1-3min) → title card → flashback from the beginning. Pro: hooks immediately; risk: audience confusion. Each segment is its own space, best for AI generation.
Hot opening (Linear Build): establish scene → introduce character → conflict begins. Pro: narrative clarity; risk: front section boring.
Cases: *Pulp Fiction* cold opening; *Saving Private Ryan* hot opening; *Citizen Kane* mixed.

**D12 Flash-Forward / Flashback**
Visual cues (must write in segment description, otherwise AI generation won't recognize): color-temperature switch cold/warm, Gaussian blur, black-and-white (strong memory), slow motion, saturation reduced (yellowed), picture shake (subjective memory).
Duration: flashback 5-30s (>15s split); flash-forward 3-10s.
Cases: *Shutter Island*; *Memento* B&W/color cross; *Knives Out* flash-forward reveal; *Eternal Sunshine of the Spotless Mind* non-linear.

**D13 Climax Moment**
Structure: Building → Pause → Payoff
- Building: Wide Tracking + slow rhythm (5-10s)
- Pause: Slow Push-In + CU + silent moment (about 5s)
- Payoff: Low Angle + Slow Motion + Music Hit (5-15s)

Cases: *Gladiator* opening ring-tracking slow-mo; *The Lord of the Rings* Mount Doom low-angle epic music; *The Matrix* Neo flying 360° ring-track; *Avengers* assemble.

**D14 Artsy Long Take**
Core: use in-camera time to replace editing. Shot length itself is narration.
Representatives: Tarkovsky / Abbas Kiarostami / Hou Hsiao-hsien / Bi Gan / Tsai Ming-liang.
AI difficulty: single-shot continuous action is extremely challenging for AI.
Substitute plan: split the long take into multiple 10-15s short segments, each its own space; inter-segment continuity uses very slow camera-move continuity (same camera position micro-shift + light continuity). Segment count determined by content. Note: Kling/MINIMAX optimal range ≤10s; beyond can split or switch to Seedance, executor handles flexibly.

**D15 Film Noir / Black Humor**
Core: high-contrast shadow + flashback narrative + moral ambiguity.
Segmentation beats: establish segment Wide + shadow; reveal segment Slow Push-In + CU; reversal segment Match Cut.
Cases: *Se7en* slow reveal reversal ending; *Pulp Fiction* chapter flashback; *Fargo*; *Gone Girl*.

**D16 Ensemble Disaster Film**
Structure: multi-viewpoint quick cuts + slow-mo Hero shots interspersed. Tension and relaxation alternating.
Segmentation beats: extreme long shot establishing disaster → multi-viewpoint details each 5-10s → Hero slow-mo + key reaction → ending reveal.
Cases: *2012*; *The Day After Tomorrow*; *Independence Day*; *Avengers* team battle.

### E-Series · Commercial Ad / TVC (E1-E18)

Quick-reference table (recommended segment duration is range reference; segment count has no requirement):

| Formula | One-liner | Recommended duration |
|---|---|---|
| E1 | AIDA | 3-5s |
| E2 | PAS Pain-point | 5-10s |
| E3 | BAB Bridge | 5-10s |
| E4 | 30s Golden Split | 3-5s |
| E5 | 60s Cinematic | 5-10s |
| E6 | 15s Short | 2-5s |
| E7 | Product Hero Moment | 2-3s |
| E8 | Cut on Beat | 1-3s |
| E9 | Story type | 5-10s |
| E10 | Demonstration type | 5-10s |
| E11 | Emotion type | 5-10s |
| E12 | Humor type | 5-10s |
| E13 | Celebrity endorsement | 3-5s |
| E14 | Category-specific | Category-dependent |
| E15 | Brand ending | 1-3s |
| E16 | First-3s Hook | 1-3s |
| E17 | First-person POV | 5-10s |
| E18 | Comparison type | 5-10s |

**TVC Universal Golden Structure (Read This First)**
30s standard template:
```
0-3s    Hook       Visual/auditory hook, stop the viewer
3-7s    Problem    Problem reveal, build empathy
7-18s   Story      Core story / demonstration (11s key segment)
18-25s  Reveal     Product hero shot
25-28s  Mnemonic   Brand signature
28-30s  CTA        Call to action
```
60s template: 0-5s Hook / 5-15s Setup / 15-25s Conflict / 25-45s Resolution / 45-55s Reveal / 55-58s Mnemonic / 58-60s CTA
15s template: 0-2s Hook / 2-10s Reveal + selling points / 10-13s Benefit / 13-15s CTA + Logo
The 7-8 second rule: YouTube data shows viewer attention peaks at 7-8 seconds. Core product showcase must fall in the 7-25s window.
⚠️ This is a window, not a deadline. E11 emotion-type / E9 story-type placing the product at 18-25s is normal and correct. The only red lines are: product first appearance not later than 25s; at 7-8s there must be a core event (doesn't have to be product) carrying attention peak.

**E1 AIDA**: Attention (0-5s) → Interest (5-15s) → Desire (15-25s) → Action (25-30s). Beat examples: Hook → establish scene → product story → Hero Moment → Mnemonic → CTA. Cases: Coca-Cola "Taste the Feeling"; Dove Real Beauty.

**E2 PAS Pain-point**: Problem → Agitate (intensify urgency) → Solution. Suits: health products, insurance, SaaS, medical, education, finance. Beats: pain-point scene → pain-point intensification → product intervention → Benefit + CTA. Rhythm design: Problem segments use close-up + fast camera move to create anxiety; Solution segments slow down to medium/wide for relief — the rhythm contrast itself is the persuasion. Cases: Proactiv; various insurance ads; Slack / Notion transformation ads.

**E3 BAB Bridge**: Before (problem state) → After (ideal state) → Bridge (product as bridge). Suits: SaaS, tools, transformation, education, fitness. Beats: Before → After → Bridge product close-up → CTA. First 2 seconds show the chaos before the change; 3-5 seconds flash-cut to the ideal state after change — this flash cut is the strongest cut-point in the whole film, must use Match Cut.

**E4 30s Golden Time Split**: i.e., the 30s standard template above. The most commonly used TVC main formula; if unsure, use it. Cases: Apple iPhone series; Samsung Galaxy S series.

**E5 60s Cinematic**: Micro three-act + complete emotional arc. See the 60s template above. Resolution segment (25-45s, 20s) is the key segment; recommend splitting into several 5-10s short segments per content. Cases: Apple iPhone 15 Pro; Nike Dream Crazy; John Lewis Christmas ads; Google Year in Search.

**E6 15s Short**: Single Hook + single Reveal + brand anchor. See the 15s template above. Suits: Instagram Reels, TikTok, in-feed delivery. Key point: tell one thing only. Each segment 2-5s. Hook must complete pattern interrupt within 0-2s.

**E7 Product Hero Moment**: 0.5-2s slow-motion product close-up. Key techniques: 90°/180°/360° rotation for dimensionality; slow motion; side-backlight / top-light / edge-light lighting; macro material close-up. Beats: product rotates in → close-up lighting → material macro → brand signature. Interaction action key points: hand grip, opening/closing, material close-up — action must be slow and stable, letting the audience see details. Cases: Dyson Airwrap / V11; Apple launch-event-style ads; luxury perfume; car product close-up.

**E8 Cut on Beat Rhythm Editing**: BPM determines cut points. Strong beat = big action; weak beat = reaction.

| BPM | Feel |
|---|---|
| 60-80 | Relaxed, elegant |
| 90-110 | Fast-paced, energetic |
| 120-140 | Tense, sporty |
| 150+ | Extreme, explosive |

Segmentation: each segment corresponds to 1 beat (1-3s). Must write BPM and which beat each segment falls on in the table. Cases: Nike / Adidas / Pepsi / Red Bull / Beats sports ads.
Companion techniques:
- Tempo Ramp: slow-to-fast builds tension; commonly used in 30s TVC mid-section
- Silence Moment: silence at the most critical moment, Apple classic technique, instantly focuses attention

**E9 Story Type**: Micro three-act + Twist reversal (story-ad core). 60s beats: Setup → Conflict → Resolution + Twist → product + CTA. Twist must have a clear turning point, and the cut at that turn is usually a SMASH CUT. Cases: Google Year in Search; John Lewis Christmas; Apple Shot on iPhone; Budweiser Super Bowl.

**E10 Demonstration Type**: pain point → process → effect. Key point: camera follows the action; demonstration must be clear; effect must be visualized. Beats: pain-point scene → product demonstration process → effect comparison → CTA. The effect segment must use Before/After comparison (can pair with E18 split-screen). Cases: iRobot Roomba; Dyson V11; OXO.

**E11 Emotion Type**: evoke memory + empathy. Emotional thread throughout, score drives emotion, visuals soft (warm tones, slow rhythm). Beats: everyday scene → emotional climax (each 5-10s) → product / brand symbol → CTA + Logo. Cases: Coca-Cola holiday ads; IKEA warmth; Google Year in Search.

**E12 Humor Type**: displacement + reversal + punchline placement. Key points: punchline must be accurate to the second at the expected position; reversal must be sudden; comedy rhythm tight. Beats: establish scene → setup → punchline eruption → product + CTA → brand signature. The cut at punchline eruption commonly uses SMASH CUT or Freeze Frame. Cases: Old Spice; Geico; Super Bowl comedy ads.

**E13 Celebrity Endorsement**: celebrity-is-brand + brief shots + high-density emotion. Beats: celebrity appearance → multiple brief shots each 3-5s → product Hero → CTA + Logo. Cuts must be fast; celebrity must be clearly identifiable in the first frame. Cases: Nike & Michael Jordan; Beats & top athletes.

**E14 Category-Specific**: This is the most practical section of TVC planning. First confirm category, then apply the corresponding template (time codes below are 30s beat examples).
- **Automotive**: vehicle tracking wide → dashboard CU → interior close-up → highway wide → engine-sound close-up → Logo + CTA
- **3C (phones/computers)**: product macro → finger interaction → screen UI animation → usage scenario → CTA + Logo
- **Beauty**: model face CU → application action macro → before-and-after comparison → brand element → CTA
- **FMCG**: lifestyle scene → story advances → product placement → brand color close-up → CTA
- **Luxury**: cultural-heritage scene → minimal display → slow-mo Hero → brand signature → CTA
- **Food**: ingredient close-up → cooking process → steam + finished Hero → family scene → CTA
- **SaaS / Tools**: pain-point scene → screen-recording demo → data visualization → customer testimonial → CTA
- **Beverages**: pouring liquid macro → bubble close-up → condensation + cheers → brand color → CTA
- **Apparel**: street scene → model walking → fabric close-up → brand symbol → CTA
- **Sports / Fitness**: athlete action → sweat/muscle close-up → breakthrough moment slow-mo → brand slogan → CTA

**E15 Brand Ending**: Logo shot (1-2s) → Brand Mnemonic (2-3s) → CTA (1-2s). Key points: Logo must be clear; Mnemonic must be unified (pick one or combine: sound / visual / action); CTA concise. Cases: Intel Inside sound; Apple ending Logo; Nike ending slogan.

**E16 First-3s Hook (Attention Capture)**: This is the lifeline of in-feed delivery. The first segment is forced to 1.5-3s high-intensity Hook.
Multi-modal pattern interrupt (break the user's scroll inertia):
- Visual interrupt (first 1.5s): unusual composition / unusual color / sudden Zoom In / high-tension face close-up
- Text interrupt: for silent browsing, reserve subtitle-style blank area in frame
- Audio/action interrupt (first 1s): explosive body action or sudden motion change, providing high-energy cut point for editing

Cases: Apple Shot on iPhone; Coca-Cola bottle explosion.

**E17 First-Person POV**: subjective shot + moving viewpoint + strong immersion. Beats: POV entry → multiple POV scenes each 5-10s → product + CTA. POV segments must have handheld or motion feel; camera-move trajectory must be written clearly in the table. Cases: FPS game ads; Tesla Autopilot visualization; GoPro.

**E18 Comparison Type**: Before / After split screen / color / scene switch. Suits: toilet cleaner, whitening toothpaste, home renovation, fitness/weight loss. Beats: Before problem state → product intervention transition → After ideal state → brand element → CTA. The Before→After transition segment is key; use Match Cut or clear visual divider (split screen / wipe). Cases: Mr Clean; whitening toothpaste; home renovation shows.

### Formula Combination Principles

- One main formula + a few local formulas. Don't stack three main formulas; the skeleton will fight.
- TVC common combinations: E4 (skeleton) + E16 (Hook segment) + E7 (Reveal segment) + E15 (ending segment) + E14 (category tonality)
- Film common combinations: D1 (skeleton) + D11 (opening) + D2/D3 (action segments) + D13 (climax segment) + D10 (overall style)
- With music BPM, E8 is always a layer — it doesn't replace the main formula, it constrains all cut-point positions.

## The Highest Standard of Editing Decisions: Murch's Rule of Six (Arbitration Basis When Rules Conflict) (2026-08 revision added)

Source: Walter Murch — editor of *The Godfather*, *Apocalypse Now*, *The English Patient*; Oscar Best Editing winner — Rule of Six in *In the Blink of an Eye*. This is the highest decision framework recognized in international editing: an ideal cut satisfies all six simultaneously; when impossible, **always sacrifice the lower-ranked one to preserve the higher-ranked one**.

| Priority | Criterion | Weight | Meaning |
|---|---|---|---|
| 1 | Emotion | 51% | Does this cut convey the right emotion? |
| 2 | Story | 23% | Does it advance the narrative / reveal information? |
| 3 | Rhythm | 10% | Does the cut point land at the rhythm's correct position? |
| 4 | Eye-trace | 7% | Is the viewer's gaze guided seamlessly? |
| 5 | 2D Plane | 5% | Is the picture's 2D composition comfortable? |
| 6 | 3D Space | 4% | Is spatial / axis continuity maintained? |

Usage rules:
- This skill's hard constraints (1-15s, total duration, cut-point must exist, column alignment) are **physical boundaries**; Rule of Six cannot override them.
- Rule of Six arbitrates "cut-quality trade-offs": when the 30° rule / axis / gaze-matching conflicts with emotional expression, allow deliberately violating a low-rank criterion to preserve a high-rank one (e.g., sacrifice axis for emotion), but must write in the "Notes" column: "Deliberately violating XX criterion, reason: ..."
- This also explains the "three cases where axis-crossing is allowed": axis-crossing sacrifices criterion #6 (space) in exchange for criteria #1-3 (emotion / story / rhythm).
- Cut-point beat reference: Murch's blink theory — blinking is the external signal of psychological cut points; cut points landing on pauses in tone, breathing, and blinking feel most natural.

Two accompanying master iron rules:
- **Schoonmaker's Performance-First** (Thelma Schoonmaker, Scorsese's lifetime editor, 50 years of collaboration): performance truth > editing continuity. An emotionally correct performance is worth sacrificing axis and gaze-matching (*Raging Bull*, *Goodfellas*).
- **Kahn's Cut-in-Motion** (Michael Kahn, Spielberg's lifetime editor, 40 years of collaboration): hide the cut point inside the action in progress; the audience doesn't notice the cut — this is the master origin of this skill's "action matching" iron rule.

## Camera Grammar

Used in Step 4. Shot size, camera move, camera height, special techniques, intra-segment shot-group configurations.

### 1. Eight Shot Sizes

| Shot Size | English | Psychological distance | Information density | Editing weight | Recommended segment duration |
|---|---|---|---|---|---|
| Extreme long shot | ELS | Distant | Very high (environment) | Segment-level | 6-15s |
| Long shot | LS | Distant | High | Segment-level | 6-15s |
| Full shot | FS | Neutral | Medium-high | Segment-level | 4-10s |
| Medium shot | MS | Neutral (social distance) | Medium | Intra-segment | 3-8s |
| Medium close-up | MCU | Close | Medium | Intra-segment | 3-8s |
| Close-up | CU | Close | Low (isolated) | Reaction-level | 1-3s |
| Extreme close-up | ECU | Very close | Very low | Reaction-level | 1-3s |
| Extreme extreme close-up | XECU | Oppressive | Very low | Reaction-level | 1-3s |

Why shot size determines duration (basis for hard rule #4): audiences need different visual absorption times.
- Extreme long shot's information spreads across the frame; viewers need global visual scanning to build a spatial concept → give 6-15s with slow camera moves
- Medium shot matches daily observation habits; advances by action completeness or dialogue pattern → 3-8s
- Close-up focus is extremely concentrated; viewers absorb instantly → 1-3s; longer becomes draggy

Violating this mapping must be justified in the table (e.g., a long ECU creates staring-pressure, intentionally anti-conventional).

Shot size ↔ focal length ↔ diagonal FOV:

| Shot Size | Focal length | Diagonal FOV |
|---|---|---|
| ELS | 12-24mm | 107° (wide rectilinear) |
| LS | 24-35mm | 84° (classic wide) |
| FS | 35-50mm | 47° (standard normal) |
| MS | 50-75mm | 29° (short telephoto portrait) |
| MCU | 75-100mm | 29°-18° |
| CU | 100-150mm | 18° (classic telephoto) |
| ECU | 150-300mm | 8° (super-telephoto) |
| XECU | 300mm+ | 8°+ |

Marking FOV degrees for AI generators is more reliable than marking mm — most AI video models respond more stably to FOV descriptions.

Shot size's psychological energy:
- Long shot / extreme long shot: build spatial feel, oppression, smallness, objective detachment
- Medium shot / medium close-up: daily conversation, natural communication, narrative subject
- Close-up / extreme close-up: emotional focus, character inner state
- Extreme extreme close-up: detail, reaction, tension, pressure

### 2. Three Rhythms of Shot-Size Transition

- Progressive push-in (ELS → LS → MS → CU): most aligned with human cognition; used at scene opening to gradually build time-space feel and emotional resonance
- Sudden jump (ELS → ECU direct cut): breaks psychological expectation, creates strong visual impact and dramatic turn. Used at emotional turning points
- Reverse reveal (ECU → LS): starts with suspenseful isolated close-up, then cuts to wide to reveal the object's unexpected environment. Used for suspense creation and situation reveal

### 3. Twelve Camera Moves

Six basics:

| Camera move | Definition | Application |
|---|---|---|
| Pan | Camera horizontal rotation | Reveal space, follow action, transition |
| Tilt | Camera vertical rotation | Reveal height, emphasize vertical space, epic opening |
| Dolly | Camera forward/back movement | Enter/exit space, emotional progression, key-frame magnification |
| Truck | Camera horizontal parallel movement | Follow subject, parallel scenes |
| Pedestal | Camera vertical up/down movement | Height contrast, viewpoint change |
| Crane/Jib | Long-arm complex movement | Epic opening, segment-ending reveal, space transition |

Six specials:

| Camera move | Definition | Application |
|---|---|---|
| Steadicam | Wearable stabilizer long tracking | Long-segment no-cut, complex space movement, subjective viewpoint |
| Handheld | Micro shake | Documentary feel, tense chase, war scenes |
| Drone | UAV aerial | City/nature reveal, segment-level establishing shot, epic feel |
| Roll | Camera axis tilted | Unease, psychological imbalance, subjective vertigo |
| Whip Pan | Extremely fast Pan creating blur | Transition, energy eruption, comedy effect |
| Push-In | Slow advance toward subject | Emotional progression, reveal secret, segment climax |

Film vs ad camera-move preference:

| Camera move | Film | Ad |
|---|---|---|
| Dolly | High | Very high (stable product display) |
| Push-In | High | Very high (emotional progression) |
| Handheld | Very high (action films) | Less |
| Drone | High | High |
| Crane / Steadicam / Truck | High | Medium |
| Pan / Tilt | Medium | Less |
| Whip Pan | Medium | Medium |
| Roll | Low | Low |

Key difference: ads prefer stable + slow rhythm (so audience sees the product clearly); films prefer dynamic + rhythm variation (narrative tension).

Camera-move writing (important) — don't just write "push-in"; write the start and end states:
- ❌ slow push in
- ✅ MS start (subject occupies 40% of frame) → slow push in 3s → MCU end (subject occupies 65% of frame), camera height unchanged, eye-level maintained

Because AI generation needs to know what the first and end frames look like; only then can it interpolate the middle.

### 4. Camera-Height Psychology (2026-08 revision added)

| Height | Psychological effect | Typical usage |
|---|---|---|
| Eye-level | Neutral, equal, trustworthy | Default narration, dialogue |
| High angle | Weak, trapped, observed | Victim, loneliness, God's-eye reveal |
| Low angle | Authority, threat, epic | Villain entrance, hero moment (D13 Payoff) |
| Dutch angle | Imbalance, unease, loss of control | Psychological thriller (with Roll) |

Writing requirement: camera height must be written into the "Camera Move" column (e.g., "low angle upward tilt 15°"); adjacent-segment camera-height sudden change = emotional signal, must align with emotional arc, no random variation.

### 5. Twenty-Two Special Editing Techniques (2026-08 revision: 17 → 22)

Transition type (8)
- **Match Cut**: shape/action/light/direction matching across scenes. Cases: *2001: A Space Odyssey* bone-satellite; David Lean *Lawrence of Arabia* blowing out match → desert sunrise (triple match: action + graphic + color, the most classic Match Cut in film history); *Oldboy* corridor
- **Jump Cut**: skip the middle process. Same-camera-position jump cut / Wong Kar-wai frame-extraction jump cut. For time compression, MTV rhythm, psychological state
- **Cross Cut**: parallel narration, multi-line parallel creating suspense, final convergence
- **SMASH CUT**: sudden hard cut creating shock. For dream break, turning point, comedy effect
- **WHIP CUT**: Whip Pan + Cut. For energy eruption, comedy beat, segment transition
- **Invisible Cut (new)**: use black screen, subject / occluder sweeping across lens, whip-pan blur, fast push into darkness to hide the cut point, creating "one-take" illusion. Cases: *Birdman* whole-film pseudo-one-take, *1917*, Hitchcock's *Rope*. Planning writing: previous-segment end frame writes "subject / occluder fully obscures lens to full black"; next-segment first frame "emerges from full black"
- **Object Wipe / Censor Wipe (new)**: foreground object sweeping across the frame to occlude the view, then cut to next scene; Spielberg's signature technique. Cases: *Raiders of the Lost Ark*, *Schindler's List*
- **Axial Cut (new)**: camera axis stationary, only push/pull along the axis for the same subject, creating a "sucked-in" psychological impact. Cases: *Citizen Kane*, *Jaws* beach segment. Note: axial cut is same-camera-position same-angle different-shot-size, an intentional exception to hard rule #5 (30° rule), must be noted in the remarks column

Rhythm type (6)
- **Speed Ramp**: speed variation — accelerate 300% (action films) / slow-motion 50% (climax)
- **Reverse**: reverse playback — reveal secret, visual impact
- **Freeze Frame**: emphasize moment, segment divider, comedy pause
- **Time Stretch/Compress**: seamless variable speed, artsy films, emphasize detail
- **Stutter**: same action repeated several times, MTV rhythm, stylized
- **Flash Cut / Whiteout (new)**: cut to pure white then out of frame, for explosions, trauma, memory flashbacks. Case: *Saving Private Ryan* Omaha concussion segment. Post-production one-frame white field suffices

Space type (3)
- **Split Screen**: simultaneous multi-viewpoint, Before/After comparison, multi-character parallel
- **PIP (Picture-in-Picture)**: educational ads, anchor-style content, multi-info display
- **Frame within Frame**: use objects within the frame to create framing, composition emphasis, psychological isolation (Tarkovsky style)

Time type (4)
- **Flash Forward**: 3-10s. Visual cues: Gaussian blur / color-temperature shift / slow motion
- **Flashback**: 5-30s (>15s split). Visual cues: black-and-white (strong memory) / Gaussian blur / warm tones (warm memory)
- **Slow / Fast Motion**: slow-motion for emotional emphasis, action climax; fast-motion for time passing, energy eruption
- **Time Freeze**: screen elements all static, protagonist highlighted, dramatic effect, ad stylization

Sound type (1, new category)
- **Sound Bridge (new)**: sound crosses the cut point to stitch two spaces together; a cross-scene metaphor version of J/L-Cut. Case: *Apocalypse Now* ceiling-fan sound → helicopter sound. Post-production implementation; written into "Audio Key Points" and Sheet6 "Audio Transition" columns

### 6. AI Generation Friendliness (Check This First When Choosing Techniques)

| Technique | Friendliness | Notes |
|---|---|---|
| Match Cut | ⭐⭐⭐ | Easy generation, clear action alignment |
| Jump Cut | ⭐⭐⭐ | Easy generation, same-camera different-time |
| Speed Ramp | ⭐⭐⭐ | Easy generation |
| Reverse | ⭐⭐⭐ | Easy generation |
| Freeze Frame | ⭐⭐⭐ | Easy generation |
| Axial Cut | ⭐⭐⭐ | Camera fixed, only shot-size change, easy generation |
| Flash Cut | ⭐⭐⭐ | Post-production one-frame white field |
| Sound Bridge | ⭐⭐⭐ | Post-production implementation |
| Split Screen | ⭐⭐ | Medium, requires precise alignment |
| Flash Forward / Back | ⭐⭐ | Medium, visual cues must be explicit |
| Whip Pan | ⭐⭐ | Medium, speed must be precise |
| Crane Movement | ⭐⭐ | Medium, motion must be stable |
| Invisible Cut | ⭐⭐ | Occlusion / full-black timing must be precisely written into end frame |
| Object Wipe | ⭐⭐ | Occluder trajectory must be written explicitly |
| Drone | ⭐ | Hard, complex motion trajectory |
| Frame within Frame | ⭐ | Hard, composition must be precise |
| Single-shot minute-level long take | ⭐ | Very hard, recommend splitting |

Planning principle: ⭐⭐⭐ techniques can be used freely; ⭐ techniques either avoid or give a downgrade plan in the table (e.g., Drone extreme long shot → fixed-camera wide-angle + slow Tilt).

### 7. Intra-Segment Shot-Group Configurations

One content segment = one AI generation = 1-15 seconds. Segments can be single-shot, or have shot-size evolution. Four common configurations:

- **A. Fixed single shot (most stable)**: whole segment one shot-size one camera position, only subject moves. Suits: CU reaction shot, product static display, single-line dialogue. AI friendliness: highest. When unsure, use this.
- **B. Intra-segment shot-size evolution (recommended)**: use camera move to create shot-size change. Writing: `MS start → slow dolly in 4s → MCU end`. Suits: emotional progression, reveal, Hero Moment. AI friendliness: high. This is the most cost-effective configuration in 1-15s segments.
- **C. Intra-segment space reveal**: camera move reveals new information. Writing: `CU hand close-up → tilt up 2s → MS reveals character's face`. Suits: reverse reveal, suspense decryption. AI friendliness: medium. Must clearly write "what is seen before reveal, what is seen after reveal."
- **D. Intra-segment speed variation**: writing: `Normal speed 0-2s → speed ramp → 30% slow-motion 2-5s`. Suits: action climax, Hero moment, breakthrough moment. AI friendliness: medium-high. Speed-switch point must be precise to the second.

**Maximum 1 shot-size jump per segment** (consistent with platform shared hard constraint) — stuffing more than two jumps makes it an uncleanly-cut two-segment sequence, not a shot group.

### 8. Common Shot Combination Templates

Intra-segment combinations:

| Segment type | Shot group |
|---|---|
| Establishing segment | Wide Establishing → Medium Shot → Close-Up |
| Action segment | Wide Tracking → Medium Shot → ECU detail |
| Dialogue segment | MS main → Over-the-Shoulder → CU reaction |
| Emotion segment | Slow Push-In (MS→CU) → ECU eyes |
| Product Hero | ECU material macro → rotation → edge-light silhouette |

Inter-segment combinations:

| Transition type | Usage |
|---|---|
| Same shot size transition | MS → MS, must pair with 30° rule + gaze matching |
| Shot-size jump | Wide → CU, for emotional turning point |
| Shot-size progression | Wide → Medium → CU, for focusing |
| Shot-size reversal | CU → Wide, for reveal |

TVC universal shot-size chain: Establishing → Reaction → Product Macro → Lifestyle usage scene

### 9. First-Frame / End-Frame Specifications

Each segment must write these two clearly. They are the AI generation's entrance and exit, and the editor's cut surface.
First-frame requirements:
- Information-rich — first frame already contains all required subjects in their correct positions
- No empty shots waiting for subject to enter
- No delayed character reveal
- Spatial relationships readable in the first frame

End-frame requirements:
- Write subject position (which fraction of the frame)
- Write action-vector direction (left/right/forward/back/up/down)
- Write action-completion (action finished? Or paused midway to leave for next segment?)
- High-speed action segments: write whether to retain motion blur

Write these two solidly, then the editor has something to cut, and the AI generator knows where the end frame must land.

## Continuity & Transitions

Used in Step 5. This is the technical core of this skill.
Discrete AI-generated video fragments have no inherent continuity. Continuity must be designed into each segment's first/end-frame constraints before generation — adding it back after generation is impossible.

### Seven Continuity Iron Rules

Check adjacent segments in pairs; every rule must pass.

1. **180° Axis Rule**: define an imaginary action axis between subjects; the camera can only move within a half-circle on one side of the axis. Axis-crossing = subject's left-right position flips = viewer loses spatial orientation. Planning writing: if segment A is character A looking from left to right, segment B must explicitly constrain character B to look from right to left. Write "Axis side: camera-left / camera-right" in the table. Three cases where axis-crossing is allowed: crossing during follow-shot of subject motion; inserting a neutral front-facing shot as buffer; deliberately crossing axis to express chaos / disorder. These three must note in the table as deliberate (per Murch Rule of Six: sacrifice criterion #6 space in exchange for emotion/story/rhythm).
2. **Eyeline Match**: character looks at A; next segment must connect to A. And gaze angle must be complementary. Planning writing: segment A marks `looking 45° off-camera right`; segment B marks `looking 45° off-camera left`. If angles don't match, viewers feel the two aren't in the same space. Companion: composition must preserve lead room in front of the character's gaze.
3. **Match Cut on Action**: hide the cut point inside the subject's body movement or gaze shift. When tracking continuous motion, human vision automatically ignores the instantaneous discontinuity from frame jumps. Planning writing: previous segment's end specifies an unfinished action (e.g., "fist thrust toward camera, fist reaches 70% position in frame"), next segment's start specifies the continuation of that action (e.g., "door pushed open, continuing outward from 70% position in frame"). This is the strongest technique for discrete fragments to naturally latch (Kahn's cut-in-motion principle).
4. **30° Rule / 20% Shot-Size Change**: when continuously cutting the same subject between two shots, the camera angle must change by at least 30°, or focal length / shot size must change by at least 20%. Violation = micro-visual misalignment causing jump-cut flicker feel. This is the basis of hard rule #5. Adjacent segments same shot size same angle = accident. The only deliberate exception: Axial Cut (must be noted).
5. **Triangle Camera-Position System**: single person → two people → reverse shot. Standard camera-position layout for dialogue scenes; three positions form a triangle, all on the same side of the axis. Planning writing: label position numbers (A/B/C) for dialogue segments; ensure position reuse is consistent within the same dialogue scene.
6. **Shot/Reverse-Shot / Over-the-Shoulder Shots**: foundational grammar of dialogue scenes. In over-the-shoulder shots, the foreground shoulder occupies consistent ratio (usually 15-25%) across adjacent segments.
7. **L-Cut / J-Cut (Sound-Picture Offset)**: L-Cut: previous segment's sound continues into next segment's picture (picture cuts first, sound cuts later); J-Cut: next segment's sound enters earlier into previous segment's picture (sound enters first, picture cuts later). Planning writing: write in Sheet6 Inter-Segment Transition Table's "Audio Transition" column. These two techniques make hard cuts sound softer; the cheapest way to elevate final-cut texture.

### High-Dynamic Segment Special Rules

When high-frequency cuts (1 cut per second, near the 1s lower bound), the rules above aren't enough; add these three:

- **Eye Trace**: precisely match the screen coordinates of viewer visual focus points across adjacent cuts. Connect the motion vector of the previous shot's endpoint seamlessly with the focus point of the next shot's start; viewers don't need to re-find focus after the cut. Planning writing: write focus coordinates in Sheet6, e.g., `eye_trace: [0.5, 0.5] → [0.5, 0.45]` (normalized coordinates).
- **Cross-Cross Center Composition**: strictly lock key visual information at frame center. Viewer's gaze doesn't need to jump between screen quadrants; information absorption efficiency greatly improves, allowing cut frequency to rise to one cut per second without visual fatigue. Case: *Mad Max: Fury Road* whole film 2700+ cuts without chaos, relying on this rule. Planning writing: all segments in high-dynamic segment groups inject a uniform constraint — subject strictly at frame center. Even if each segment is only 1 second, the editor can directly concatenate, and viewers absorb smoothly.
- **Dynamic Frame-Rate Control / Frame Extraction**: post-production manually removes specific action frames, creating mechanical, explosive action staccato, enhancing dramatic tension of strikes and collisions. Planning writing: in the segment's "Special Effects" column mark `frame extraction x frames`, and note this is a post-production instruction to the editor, not an AI generation parameter. **When you need faster psychological rhythm than 1s, use frame extraction / variable speed, don't break the segment-length lower bound.**

### Transition Technique Quick-Reference

| Cut type | What it latches onto | Applicable scenario | AI friendliness |
|---|---|---|---|
| Hard Cut | Action / gaze / spatial logic | Universal default | ⭐⭐⭐ |
| Match Cut (action) | Action vector continuity | Cross-scene transition, energy transfer | ⭐⭐⭐ |
| Match Cut (graphic) | Similar geometry shape + position | Metaphor, poetic transition | ⭐⭐⭐ |
| Match Cut (light) | Light-shadow boundary alignment | Time jump, atmosphere transition | ⭐⭐ |
| Match Cut (color) | Main color block alignment | Brand-color spanning, emotion transition | ⭐⭐⭐ |
| Jump Cut | Same-camera time jump | Time compression, psychological state | ⭐⭐⭐ |
| SMASH CUT | Strong contrast (quiet → explosion) | Turning point, punchline, dream break | ⭐⭐⭐ |
| WHIP CUT | Whip-pan blur connection | Energy eruption, comedy beat | ⭐⭐ |
| Cross Cut | Two lines alternating | Parallel narration, suspense | ⭐⭐⭐ |
| Fade In/Out | Brightness gradient | Farewell, death, time jump | ⭐⭐⭐ |
| Dissolve | Two pictures overlay | Memory, time passing | ⭐⭐ |
| L-Cut / J-Cut | Sound before/after picture | Dialogue, atmosphere continuation | ⭐⭐⭐ (post-production) |
| Invisible Cut | Full black / occlusion connection | Pseudo-one-take, time-space stitching | ⭐⭐ |

### Transition Constraint Writing Specification

Each seam must write three things: cut type, matching element, specific cut-point parameters.

❌ Failing example: `Segment 3 → Segment 4: hard cut` — no matching element; the editor doesn't know which frame to cut on; the AI generator doesn't know what the end frame must look like.

✅ Passing example:
```
Segment 3 → Segment 4 | Match Cut (action)
Segment 3 end frame: @HERO1 right hand pushes door, palm reaches 65% position on frame's right side, arm extended but incomplete, retains slight motion blur, gaze toward right-front
Segment 4 first frame: interior viewpoint, door panel continues to be pushed inward from 65% position on frame's right side, motion direction consistent (left→right), light transitions from dark to bright
Cut-point: palm / door panel's screen coordinates and motion vector fully align
Axis: throughout camera-left, no axis-crossing
Audio: J-Cut, segment 4's interior ambience enters segment 3 0.4s early
```

Category templates:
- Action matching: previous-segment end-frame action [specific action] stops at [completion], vector direction [direction], subject at frame [coordinate]; next-segment first-frame action [continuation] starts at [same coordinate], vector direction [same direction]
- Graphic matching: previous end-frame: [geometric body A] at frame [coordinate], occupies frame [ratio], outline [shape description]; next first-frame: [geometric body B] at [same coordinate], occupies [same ratio], outline [same shape]. Example: round manhole cover → full moon; pupil → tunnel exit; wheel → vinyl record; match flame → desert sunrise
- Gaze matching: previous: [character A] looking [angle]° off-camera [left/right]; next: [looked-at object] at corresponding position, or [character B] looking [complementary angle]° off-camera [opposite]
- Color / light matching: previous end-frame main color [value / description], light-shadow boundary at frame [coordinate]; next first-frame main color [same color family], light-shadow boundary at frame [same coordinate]

**Nike "You Can't Stop Us"-style cross-scene matching**: this is the technique most worth replicating in AI segmented generation, because it naturally adapts to discrete fragments. Method: in segment N's end-frame description and segment N+1's first-frame description, use completely identical motion vectors and body-posture parameters.
- Segment 1: tennis player swings racket, left to right, ends at 45° angle
- Segment 2: golfer swings club, left to right, starts at 45° angle

This "pre-positioned matching design" lets human editing only need one Match Cut at the action landing point to achieve stunning seamless cross-scene transitions. Suits: brand spots, sports ads, montage segments, multi-line convergence.

### Inter-Segment Transition Self-Check List

Before Step 6 delivery, run through every seam:
- [ ] Has explicit cut type (not empty, not "TBD")
- [ ] Has specific matching element (not "action transition" platitudes; write which action, what coordinate)
- [ ] No axis-crossing, or axis-crossing is noted as deliberate
- [ ] Gaze directions complementary and angles align
- [ ] Adjacent segments' shot size or angle has sufficient change (30° / 20%)
- [ ] High-dynamic segment groups have uniformly injected center-composition constraint
- [ ] Previous segment's end-frame and next segment's first-frame descriptions can be matched (read the two sentences side by side, does the logic flow?)
- [ ] Audio transition marked (hard cut / L-Cut / J-Cut / music continuation)

Any missing item, this seam is a planning failure. Go back and fix.

## Delivery Specs

Used in Step 6. Field definitions + XLSX structure + complete examples.

### I. Segment Master Field Definitions (29 columns, identical to Sheet1/CSV header)

| Field | Required | Description |
|---|---|---|
| Segment # | ✓ | S01, S02… two-digit numbers, easy to sort |
| Timecode | ✓ | Position in final cut, e.g., 00:07-00:12 (over 60 min may use hh:mm:ss) |
| Duration (s) | ✓ | Seconds, between 1-15 |
| Narrative function | ✓ | Hook / Setup / Conflict / Reveal / Mnemonic / CTA / Climax / Transition… |
| Formula source | ✓ | The formula number that segment follows, e.g., E4-Segment 3 / D2-Acceleration Segment |
| Scene TAG | ✓ | @TAG, must be defined in scene sheet |
| Appearance elements | ✓ | Character / prop @TAG list, comma-separated |
| Shot size | ✓ | ELS/LS/FS/MS/MCU/CU/ECU/XECU. If intra-segment evolution, write MS→MCU |
| Camera move | ✓ | Include start/end states and camera height, e.g., "slow dolly in, MS start→MCU end, eye-level" |
| Shot-group config | ✓ | Fixed single shot / shot-size evolution / space reveal / speed variation |
| Visual content | ✓ | Editing intent, not art copy. 20-40 chars to explain what this segment is doing and why it's shot this way |
| First-frame state | ✓ | Subject position + spatial relationship, must be information-rich |
| End-frame state | ✓ | Subject position + action vector + completion |
| Emotional intensity | ✓ | 1-10. Used to validate rhythm density matches emotional arc |
| Music beat | ○ | With BPM, e.g., "beats 12-16, strong beat on 12"; no music fill [None] |
| Audio key points | ✓ | Key sound effects / dialogue / silence |
| Actor dialogue | ✓ | That segment's actual dialogue. Verbatim match with "Original Script Paragraph Reference" preferred; after "Director Rewrite" marker, allowed ≥ 80% literal overlap. No dialogue fill [None] |
| Original script paragraph reference | ✓ | Corresponding script original excerpt (full line of dialogue or a key action description), 100% verbatim, this is dialogue's source of truth, must not be rewritten, truncated, or reworded. Dialogue segment cites dialogue; non-dialogue segment cites corresponding key action original text; if script has no corresponding original (pure transition) fill [None] |
| Script-element correspondence | ✓ | Right after "Original Script Paragraph Reference" column. Fill F001/F002 (corresponding to "Element Exhaustive Checklist" number); one-to-many write F001+F003; fill `-` if no correspondence. See Stage B.1 |
| Director omission/compression reason | ✓ | Right after "Script-Element Correspondence" column. No omission fill `[Fully landed]`; omission/compression mandatory, format see B.2: `[Type:Specific director logic:Impact scope]`, must reference F number |
| Special effects | ○ | Slow-mo / Speed Ramp / Freeze / Frame Extraction / Split Screen / Flash White, etc.; none fill [None] |
| Transition type | ✓ | Cut type (detailed parameters in Sheet6 Inter-Segment Transition Table) |
| Cut-point | ✓ | One-sentence cut-point (what this segment latches onto with the next) |
| AI generation difficulty | ✓ | ⭐/⭐⭐/⭐⭐⭐, criteria see below. ⭐ must give downgrade plan |
| Generation platform | ✓ | Mark 【SD】/【KL】/【H3】, used by downstream AI generators to fine-tune prompts |
| Downgrade plan | ○ | ⭐ segments must fill. Example: Drone→fixed-camera wide + Tilt. Non-⭐ segments fill [None] |
| Full segment elaboration | ✓ | Polished natural-language narrative segment (dual-segment 120-200 chars), combining that segment's plot + audiovisual information + dialogue. Taboos: segment #, AI generation difficulty, generation platform, @TAG, field names (e.g., "duration" / "shot size") and other metadata and labels must not enter the elaboration column. AI generators can copy-paste this as prompt draft |
| Integrity self-check | ✓ | Second-to-last column (before Notes column). Write `✓` or `⚠ Missing F0XX:…`. See Stage C.1.7 |
| Notes | ○ | Special reminders for AI generator or editor; none fill [None]; when deliberately violating continuity rules, write here "Deliberately violating XX, reason: …" |

**AI Generation Difficulty Criteria**
Note direction: ⭐⭐⭐ = easiest to generate, ⭐ = hardest (same direction as the AI friendliness table in the Camera Grammar chapter above). Take the segment's hardest element's lowest score:

| Rating | Criteria |
|---|---|
| ⭐⭐⭐ Easy | Fixed camera or single simple camera move; single subject; no complex physics (water/fire/smoke/crowds); no precise alignment requirements |
| ⭐⭐ Medium | Intra-segment shot-size evolution or speed variation; 2-3 subjects needing to maintain relative positions; precise graphic / action matching with adjacent segments needed; medium physics (rain, fabric, liquid) |
| ⭐ Hard | Complex camera-move trajectory (Drone / Crane / long-distance Steadicam); 3+ person crowd staging; precise composition (Frame within Frame / split-screen alignment); continuous single shot over 10s (especially hard for Kling/MINIMAX); complex physics (explosions, crowd fluid, fine hand operation) |

⭐ segments must write an alternative design in the "Downgrade Plan" column, e.g., ⭐ original design Drone dive pull-back. Downgrade: fixed high-camera-position wide-angle + slow Tilt down + post-production slight push-pull, preserving "looking down at the city" spatial information suffices.

Platform capability differences → affect difficulty rating (soft reference):

| Platform | Optimal range | Special capability | Impact |
|---|---|---|---|
| Seedance 2.5 | 10-15s | Natural-language action chain | 5-10s segments can freely use shot-size evolution |
| Kling | 5-10s | Strong first-frame constraint | >8s segments recommend downgrading camera-move complexity |
| MINIMAX H3 | 5-10s | Strong first/last-frame constraint | Match Cut transitions most suited |

### II. XLSX 7-Sheet Delivery Specification (Sole Deliverable)

```
{ProjectName}_SegmentGenerationPlan.xlsx
├── Sheet1 · Segment Master (frozen header + Full Segment Elaboration column, 29 columns)
├── Sheet2 · Character Sheet
├── Sheet3 · Scene Sheet
├── Sheet4 · Prop & Product Sheet
├── Sheet5 · Brand-Element Sheet (TVC only; non-TVC keeps this sheet filled with [None])
├── Sheet6 · Inter-Segment Transition Sheet
└── Sheet7 · Segment-Group Overview (top: editing-plan explanation + content-integrity statement)
```

**Sheet1 · Segment Master (frozen header)**
Call `openpyxl.Workbook`, `ws.freeze_panes = "A2"` to physically freeze the first row; when scrolling down, the header remains visible. Column structure = 29 fields above.
Data spec: comma-containing fields must use double quotes; cells prohibit newline; @TAG fully consistent with Element Sheets.

**Sheet2-Sheet5 · Element Sheets (Detailed Appearance Description column)**
Each Element Sheet adds a column: `Detailed Appearance Description` (required, 80-200 chars). This is for AI generators to copy individually as prompt keywords; details caused by the script's plot must be written out:

| Element type | Example |
|---|---|
| Character | "13-year-old boy, thin build, brown short hair disheveled; face smeared with oil and blood (plot: fleeing in steel-furnace main workshop); sunken eye sockets, pupils dilated from fear; left cheek has a coal-ash abrasion (from hitting a steel pillar); lips cracked from dehydration. NOT fierce — a frightened boy." |
| Prop/Product | "Shotgun, black metal body, long barrel; Sarah's long use has polished a patina on the grip; right side of stock has a 5cm scratch (from being thrown against a wall by T-1000); trigger guard worn. Must remain completely consistent across S14/S15/S43/S44." |
| Scene | "Steel-furnace main workshop, steel frames everywhere (I-beams, pipes, walkways); furnace's orange-red glow reflects off all metal surfaces forming warm-tone highlights; air continuously distorting from heat shimmer visible; ground has standing water and metal debris; high-contrast shadow, the lower iron-melt gutter visible at frame edge. All G1-G2 segments must maintain this environment." |

Detailed Appearance Description column writing key points:
- Must include specific details caused by the script's plot — scratches, wear, scars, oil stains, bloodstains, break positions, etc. AI image tools reproducing these details is key to shot consistency.
- Must include visualization of personality and emotion — fierce characters: shaved head + scars; gentle characters: round face + big eyes, etc.
- Must mark cross-segment consistency — point out which segments that element must stay completely consistent in (e.g., "shotgun must stay completely consistent across S14/S15/S43/S44")
- Must exclude AI-confusing ambiguities — explicitly write "not to be used" anti-examples, like "NOT fierce — a frightened boy"
- Detail target: a person completely unaware of the script can read this column and directly write executable prompts for AI image tools

**Sheet6 · Inter-Segment Transition Sheet (added 2026-08 revision)**
One row per adjacent-segment seam. Detailed transition design (Step 5 output) lands in this table; frame-position/post-production/music-alignment notes for the editor merge into the "Editing Notes" and "Audio Transition" columns.

| Field | Required | Description |
|---|---|---|
| Seam # | ✓ | J01, J02… in order |
| Previous → Next | ✓ | e.g., S02 → S03 |
| Cut type | ✓ | Hard Cut / Match Cut (action/graphic/light/color) / Jump Cut / SMASH CUT / WHIP CUT / Fade / L-Cut / J-Cut / Invisible Cut |
| Previous-segment end-frame constraint | ✓ | Subject position, action vector, completion (cite Sheet1 end-frame state and expand to coordinate level) |
| Next-segment first-frame constraint | ✓ | Same as above (first-frame state expanded) |
| Cut-point | ✓ | Matching element + specific parameters (coordinate / angle / color value), high-dynamic segments write eye_trace normalized coordinates |
| Axis | ✓ | camera-left / camera-right; axis-crossing must note "deliberate + reason" |
| Audio transition | ✓ | Hard Cut / L-Cut / J-Cut / Sound Bridge / Music Continuation + advance amount (e.g., 0.4s) |
| Editing notes | ○ | For editor: suggested cut-point frame position (e.g., "music beat 8 strong beat"), post-production processing (frame extraction / variable speed / flash white / split screen); none [None] |

**Sheet7 · Segment-Group Overview (validation + statement carrier)**
Top two-row block: ① Editing-plan explanation (main formula + selection reason + local formulas + overall rhythm strategy + main-formula conflict trade-off explanation); ② Content-Integrity Statement (format see C.3.1).
Below that, the table:

| Segment group | Segment count | Main formula | Local layer | Duration subtotal (s) | Sum verification |
|---|---|---|---|---|---|
| G1 Establish standoff | 12 | D1 Act 1 | D9+D11 | 90 | ✓ |
| ... | ... | ... | ... | ... | ... |

Validation rule: each segment group's sum = that group's duration subtotal; each group's subtotal sum = total duration. ("Segment count" column is informational, not a metric.) Whole-film emotional-curve polyline (Step 1 output) attached below this table.

### III. Full Segment Elaboration Column Writing (Dual-Segment Structure)

Purpose: let the AI generator only need to copy this column to get that segment's plot + audiovisual + dialogue, without jumping around the 29 columns.
Core requirement: this column is a dual-segment natural-language description (120-200 chars), not an indicator listing. The first half is "plot description" letting AI understand what this segment is doing; the second half is "audiovisual design" letting AI know how to shoot.

Dual-segment structure (mandatory):
```
First segment: 【Plot Description】(40-80 chars)
  - Use natural language to write the core plot content of that segment's original script
  - Character names in English (Tang Monk / Pigsy / Sandy, not @TAG)
  - Key actions / dialogue must be copied verbatim from script
  - Purpose: let AI fully understand what this segment is "acting"
【Separator】(mandatory: blank line or explicit label)
Second segment: 【Audiovisual Design】(80-120 chars)
  - Camera's shot size, camera move, sound, light
  - First-frame / end-frame visual descriptions
  - Transition mode with next segment
  - Purpose: let AI know how to "shoot" this segment
```

Why dual-segment (pain point of AI generation prompts):
Real-test pitfall: with only audiovisual design, agents write "visually beautiful but content off-track" waste footage — because AI doesn't know what this segment is acting, can only freely improvise from visual descriptions.
Dual-segment benefits:
- Plot description first: let AI first understand what the script is acting, then hear how you shoot. This is "screenwriter thinking → director thinking" progression.
- Avoid AI improvisation: pure audiovisual descriptions make AI misunderstand plot context.
- Bridge to mainstream prompt frameworks: downstream AI generators often use this column directly to write prompts — plot description provides "subject + action + scene", audiovisual description provides "camera + lighting + motion", aligning with the two-segment structure of mainstream video-generation prompts.
- Readability: downstream workers (editors, prompt engineers) can read in 5 seconds what's being acted and how.

Writing example (2026-08 revision, example segment 12s):

Old version (wrong, only audiovisual design, missing plot description):
> Shot lasts twelve seconds, set on a desolate mountain path. Frame opens with an extreme long shot, withered vines tangled around old trees occupying the lower half, jagged rocks. Tang Monk sits upright on a roadside boulder, weary but dignified; Pigsy naps against a tree stump, belly bared to the sky; Sandy bends to pack the luggage, his back steady. A winding path extends into the depth of frame, yellow sand covering the ground, distant mountains hazy. The whole segment is a fixed single shot, high fixed camera, occasional wind rustling the kasaya through the treetops. Emotion pushed to the bottom, mountain wind wails, distant crows caw, music uses only low string long tones for setup without rendering. This segment uses empty shots as the opening strike, drawing viewers into a desolate, isolated journey, priming for the monster's appearance. End frame, far at the path's end in a distant mountain hollow, a faint white-haired figure slowly approaches — this is the next segment's White Bone Spirit third-form entry.

New version (correct, dual-segment: plot description first + audiovisual design second):
> 【Plot Description】Tang Monk and his disciples arrive at a desolate mountain path. Tang Monk sits on a roadside boulder to rest, Pigsy sits on the ground against a tree napping, and Sandy rests while organizing the luggage and packs (this segment's main plot). In a distant mountain hollow a faint white-haired old man slowly approaches — this is White Bone Spirit third-form's entry.
>
> 【Audiovisual Design】Shot lasts twelve seconds, set on a desolate mountain path. Frame opens with an extreme long shot, withered vines tangled around old trees occupying the lower half, jagged rocks. Tang Monk sits upright on a roadside boulder, weary but dignified; Pigsy naps against a tree stump, belly bared to the sky; Sandy bends to pack the luggage, his back steady. A winding path extends into the depth of frame, yellow sand covering the ground, distant mountains hazy. The whole segment is a fixed single shot, high fixed camera, occasional wind rustling the kasaya through the treetops. Emotion pushed to the bottom, mountain wind wails, distant crows caw, music uses only low string long tones for setup without rendering. This segment uses empty shots as the opening strike, drawing viewers into a desolate, isolated journey, priming for the monster's appearance. End frame, far at the path's end in a distant mountain hollow, a faint white-haired figure slowly approaches — this is the next segment's White Bone Spirit third-form entry.

Comparison key points:

| Dimension | Old version (audiovisual only) | New version (dual-segment) |
|---|---|---|
| Plot description | ❌ Missing; AI doesn't know what the segment "acts" | ✅ Natural language paragraph lets AI fully understand plot |
| Audiovisual design | ✅ Exists | ✅ Exists (placed in second segment) |
| Dialogue | Embedded in audiovisual | Embedded in plot segment (original script sentence) |
| Character names | In English | In English |
| Segment # | Not appearing | Not appearing |
| Total word count | ~150 chars | ~180 chars |
| Downstream AI comprehension | Low, easily off-track | High, accurate visual content |

Taboo list (check after writing every cell) — the elaboration column absolutely must not contain:

| Type | Example | Why prohibited |
|---|---|---|
| Segment # | S14, Segment 14 | Segment # is metadata; AI doesn't need to know which segment |
| Field name labels | Duration: 10s, Shot size: MS→ECU, Camera move:, First frame:, End frame:, Shot-group config: | This is listing table column names, not natural language |
| AI generation difficulty | ⭐⭐⭐, AI Generation Difficulty: | Metadata, not audiovisual content |
| Generation platform | 【SD】【KL】【H3】, Generation Platform: | Metadata, not audiovisual content |
| @TAG | @SARAH, @PROP_SHOTGUN | Tags are not natural language; character/prop names expand to "she" / "that shotgun" English descriptions |
| Markdown emphasis | **...**, __...__ | This is rendering a document, not prompt input |
| Field separators | \|, /, ; | Table language, not narrative language |

Writing steps (dual-segment):
- First half 【Plot Description】(40-80 chars): extract that segment's core plot from original script: character name + action + key dialogue + environment. Character names expanded to English (not @TAG): @T800 → Terminator, @JOHN → John, @WUKONG → Monkey King, @TANANG → Tang Monk, @BAJIE → Pigsy, @SHAWENG → Sandy. Key dialogue copied verbatim from script's "Original Script Paragraph Reference" column. Plot description allows plot-internal descriptions like "this segment's main plot" / "this is next segment X's entry" (not segment # metadata, but plot-logic connection).
- Second half 【Audiovisual Design】(80-120 chars):
  - Time and scene opening — write that segment's duration, what scene it lands in. Don't write "Duration 10s"; write "The shot lasts ten seconds, set in the steel-mill main workshop."
  - Subject positioning — write who's in the frame, what shot size, frame proportion. Don't write "Shot size MS→ECU"; write "The frame opens with a medium shot, Sarah's face occupying roughly fifty percent of the composition."
  - Action and dialogue (if any) — subject does what action, says what dialogue. Dialogue must be copied verbatim from "Original Script Paragraph Reference" column, no rewriting, no truncation.
  - Camera-move evolution — how the camera moves, how shot size changes. Write "The camera then begins to slowly push in, gradually gathering from medium shot to extreme close-up."
  - End frame and transition — where this segment stops, which frame, with the next segment latching onto what. Write "At end frame, the gun barrel's pointing direction forms a precise action-vector connection with the gun position when Sarah fires in the next segment."
  - Emotion and rhythm — emotion pushed to what intensity, but don't use "Emotional intensity 8" indicators; write "emotion pushed to upper position" / "pressure maxed out."

Dialogue-handling three principles:
1. Verbatim: dialogue text must match "Original Script Paragraph Reference" column exactly, including punctuation ("" ""), filler words ("啊" "呢"), pauses (ellipsis). This is dialogue's source of truth.
2. Embed in plot segment: dialogue priority goes in "Plot Description" segment, copied verbatim from script. If dialogue accompanies camera action, brief recap in audiovisual segment.
3. No-dialogue segment: skip naturally in "Plot Description" segment; no special "no dialogue" marker needed.

### IV. Element Table Field Definitions (with Detailed Appearance Description Column)

Character Table Sheet2:

| @TAG | Name | Age | Appearance keywords | Detailed appearance description | Appearance paragraphs | Emotional arc |
|---|---|---|---|---|---|---|

Scene Table Sheet3:

| @TAG | Location | Time | Lighting baseline | Detailed appearance description | Appearance paragraphs |
|---|---|---|---|---|---|

Prop & Product Table Sheet4:

| @TAG | Name | Narrative function | Detailed appearance description | Appearance paragraphs | Cross-segment consistency requirement |
|---|---|---|---|---|---|

Brand-Element Table Sheet5 (TVC only; non-TVC keeps this sheet filled with [None]):

| @TAG | Element | Type | Detailed appearance description | Appearance paragraphs |
|---|---|---|---|---|---|

### V. Complete Example (30s TVC Excerpt)

Segment Master excerpt:

| Segment # | Timecode | Duration (s) | Narrative function | Formula source | Scene TAG | Appearance elements | Shot size | Camera move | Shot-group config |
|---|---|---|---|---|---|---|---|---|---|
| S01 | 00:00-00:03 | 3.0 | Hook | E4-Segment 1 + E16 | @LOC_STREET | @HERO1 | MS→MCU | Quick push-in fast push-in, MS start→MCU end | Shot-size evolution |
| S02 | 00:03-00:07 | 4.0 | Problem | E4-Segment 2 | @LOC_STREET | @HERO1 | ECU | Fixed, micro-handheld | Fixed single shot |
| S03 | 00:07-00:13 | 6.0 | Story | E4-Segment 3 | @LOC_OFFICE | @HERO1,@PROP_KEY | LS→MS | Slow truck lateral tracking | Shot-size evolution |

(Continued)

| Segment # | Visual content | First-frame state | End-frame state | Emotional intensity | Music beat | Transition type | Cut-point | AI generation difficulty | Generation platform |
|---|---|---|---|---|---|---|---|---|---|
| S01 | Pattern interrupt: subject stands still against the flow in a crowd, surroundings high-speed moving. Attention-stop within 3 seconds | Subject already centered occupying 35%, surrounding crowd blurred trails, spatial relationship readable in first frame | Subject occupies 60%, face toward camera, eyes downcast, motion static | 4 | Beats 1-4, strong beat on beat 1 | Hard cut | Eye-gaze downward direction → S02 hand close-up position alignment | ⭐⭐⭐ | 【SD】/【KL】/【H3】 |
| S02 | Pain-point visualization: fingers repeatedly rubbing an old key, anxious body language | Hand already centered occupying 70%, key discernible, no empty-shot wait | Fingers stop at key teeth, action incomplete, leave 0.3s static | 5 | Beats 5-8 | Match Cut (graphic) | Key-teeth outline → S03 office-blinds stripes, same position and angle | ⭐⭐⭐ | 【SD】/【KL】/【H3】 |
| S03 | Recall context: empty office, subject alone crosses workstation area, establishing isolation | Subject already in frame at left 1/3, blinds-stripe light-shadow covering full frame | Subject moves to right 1/3, motion vector rightward, gait not paused | 3 | Beats 9-14 | Hard cut | Motion vector continues rightward, S04 subject enters frame from left at same height | ⭐⭐ | 【H3】(strong first/last-frame constraints, most suitable for transitions) |

Sheet6 Inter-Segment Transition Table excerpt:

```
J02 | S02 → S03 | Match Cut (graphic match)
Previous-segment end-frame constraint: key teeth centered in frame, occupying 40% of frame width, stripe direction horizontal, light-shadow boundary regular repetition
Next-segment first-frame constraint: blinds-stripe light-shadow centered in frame, occupying 40% of frame width, stripe direction horizontal, light-shadow boundary regular repetition
Cut-point: two sets of stripes' screen coordinates, period, direction fully align; cut point lands on the frame where stripes fully overlap
Axis: cross-scene, axis reset, no axis-crossing issue
Audio transition: J-Cut, S03's air-conditioning low-frequency ambience enters S02 tail 0.5s early
Editing notes: cut point suggested to land on music beat 8 strong beat, occurring in the same frame as graphic match
```

Sheet1 corresponding data row (29 columns, placeholders filled per spec):

```
Segment #,Timecode,Duration (s),Narrative function,Formula source,Scene TAG,Appearance elements,Shot size,Camera move,Shot-group config,Visual content,First-frame state,End-frame state,Emotional intensity,Music beat,Audio key points,Actor dialogue,Original script paragraph reference,Script-element correspondence,Director omission/compression reason,Special effects,Transition type,Cut-point,AI generation difficulty,Generation platform,Downgrade plan,Full segment elaboration,Integrity self-check,Notes
S01,00:00-00:03,3.0,Hook,E4-Segment 1+E16,@LOC_STREET,@HERO1,MS→MCU,"Quick push-in fast push-in, MS start→MCU end",Shot-size evolution,"Pattern interrupt: subject stands still against the flow in a crowd, surroundings high-speed moving","Subject already centered occupying 35%, crowd blurred trails","Subject occupies 60%, face toward camera, eyes downcast",4,"Beats 1-4, strong beat on beat 1","Ambient voices suppressed, music enters on beat 1",[None],"She walks against the flow of the crowd, suddenly stops, lowers her head",F001+F003,[Fully landed],[None],Hard cut,"Eye-gaze downward direction → S02 hand close-up position alignment",⭐⭐⭐,"【SD】【KL】【H3】",[None],"The shot lasts three seconds, set on a rainy night commercial street. The frame opens with a medium shot, the subject centered occupying roughly thirty-five percent of the composition, while the surrounding crowd flows past as blurred motion trails — only she stands still, walking against the flow. The visual pattern is forcibly interrupted — within the first one and a half seconds attention is captured. The camera then pushes in quickly, gathering the shot size from medium to medium close-up, the subject's face gradually approaching the camera, finally occupying about sixty percent of the frame, eyes downcast, motion completely still. The whole segment uses shot-size evolution as its shot-group logic, emotion pushed to mid-position. At end frame, the direction of the subject's downcast gaze forms a precise gaze-connection with the next segment's hand close-up position, completing the transition with a hard cut, ensuring the continuity of visual momentum.",✓,"First 1.5s must complete visual pattern interrupt"
S02,00:03-00:07,4.0,Problem,E4-Segment 2,@LOC_STREET,"@HERO1,@PROP_KEY",ECU,"Fixed, micro-handheld",Fixed single shot,"Pain-point visualization: fingers repeatedly rubbing an old key","Hand already centered occupying 70%, key discernible","Fingers stop at key teeth, action incomplete, leave 0.3s static",5,Beats 5-8,"Metal friction sound, music drops to floor noise",[None],"Her fingers repeatedly rub that old key",F004,[Fully landed],[None],Match Cut (graphic),"Key-teeth outline → S03 blinds stripes, same position and angle",⭐⭐⭐,"【SD】【KL】【H3】",[None],"The shot lasts four seconds, still on the rainy night commercial street. The frame locks on the subject's hands in extreme close-up — the hand is centered occupying seventy percent of the frame, the old key's outline clearly visible. The fingers repeatedly rub the key's surface, the metallic friction sound sharply entering the ambience, music dropping to floor noise. The micro-handheld camera brings a documentary-style tension. The whole segment uses a fixed single shot as shot-group logic, the pain-point visualization pushing emotion to mid-high position. At end frame, fingers stop at the key teeth, action incomplete, leaving a zero-point-three-second silence — this static moment forms a Match Cut transition with the next segment's blinds-stripe graphic outline, seamlessly jumping from the key's regular lines to the light-shadow boundary of the blinds stripes.",✓,[None]
S03,00:07-00:13,6.0,Story,E4-Segment 3,@LOC_OFFICE,"@HERO1,@PROP_KEY",LS→MS,"Slow truck lateral tracking",Shot-size evolution,"Recall context: empty office, subject alone crosses workstation area","Subject at left 1/3 of frame, blinds-stripe light-shadow covering full frame","Subject moves to right 1/3, gait not paused, vector rightward",3,Beats 9-14,"Air-conditioning low-frequency floor noise, distant typing sound",[None],"She walks alone through the empty office",F005,[Fully landed],[None],Hard cut,"Motion vector continues rightward, S04 subject enters frame from left at same height",⭐⭐,"【H3】","If H3 fails, downgrade to fixed camera + subject lateral walk","The shot lasts six seconds, the scene shifts to an empty office. The frame opens with a long shot, the subject already at the left one-third of the composition, blinds-stripe light-shadow covering the entire frame, air-conditioning low-frequency floor noise and distant typing sound creating a detached context. The camera then slowly tracks laterally following the subject crossing the workstation area, the shot size advancing from long shot to medium shot, the subject gradually emerging from the environmental background. The whole segment uses shot-size evolution as its shot-group logic, emotion dropping back to mid-low position, narration entering the recall segment. At end frame, the subject moves to the right one-third of the frame, gait not paused, motion vector rightward — this direction forms a precise motion-vector connection with the next segment's subject entering from the frame's left at the same height, completing the transition with a hard cut, ensuring the continuity of the walking momentum.",✓,[None]
```

### VI. Three-Platform Unified Prompt Template for AI Generators

Write prompts in this order; whether Seedance 2.5 / Kling / MINIMAX H3, all can use directly:

```
[1. First-frame description]
Subject: [who] @ [position coordinate, frame proportion]
Environment: [scene], [light]
Camera: [shot size, FOV degrees]
[2. Camera move]
[start state] → [camera move type] [duration]s → [end state]
Camera height: [height/angle]
[3. Subject action]
[action description], [completion]
[4. Duration]
[X]s
[5. End-frame state]
Subject at [coordinate], [action vector direction], [action completion]
[6. Audio]
[key sound effects / dialogue / silence / BPM]
```

Three-platform fine-tune table:

| Segment characteristic | Seedance 2.5 | Kling | MINIMAX H3 |
|---|---|---|---|
| Intra-segment shot-size evolution | ✓ Natural language action chain | ✓ Best effect within 5s | ✓ First/last-frame lock, most stable |
| Match Cut transition | Medium (depends on action description) | Strong (first frame can upload reference image) | Strong (strong first/last-frame constraint) |
| High-dynamic 1-2s segment | ✓ | ✓ | ✓ |
| Slow-motion Speed Ramp | Medium (need explicit time point) | Medium | ✓ (first/last frames can have different framerates) |
| Complex physics (fire/water) | ✓ | ⭐⭐ | ⭐⭐⭐ |

### VII. Common Delivery Defects

Before delivery, check against this table; these are the easiest mistakes:

| Defect | Symptom | Fix |
|---|---|---|
| Written as art copy | "Visual content" column full of adjectives; editing intent invisible | Each cell must answer "why is this segment in this position" |
| Transition column just says "Hard cut" | No matching element | Add specific cut-point parameters, see "Continuity & Transitions" chapter + Sheet6 |
| First/end frame lazy | Wrote "subject in middle of frame" | Add coordinate, proportion, facing direction, action completion |
| Duration doesn't sum | Sum ≠ target duration | Adjust middle narrative segments; don't touch Hook and CTA |
| Rhythm decoupled from emotion | Emotion 9 segment but gave 12s long-take | High-intensity segments shorten duration, increase cut frequency |
| @TAG orphan | Segment references @TAG not in Element Sheet | Return to Step 1 to fill Element Sheet |
| Adjacent same-shot-size same-angle | S05 MS front → S06 MS front | Trigger 30° rule or change shot size |
| High-difficulty segment with no plan | Just marked ⭐ and stopped | Must give downgrade plan |
| Platform not marked | Didn't write 【SD】/【KL】/【H3】 | Add platform marker; otherwise downstream doesn't know how to fine-tune |
| Segment duration far over platform optimal range | Wrote 14s segment on Kling | Soft handling: split, switch platform, or downgrade camera move; executor decides flexibly (hard constraint is only 1-15s) |
| Padding segment count | Padded or compressed plot to hit integer segment count | Segment count is a natural result of content partitioning; remove preset segment-count target |

### VIII. Boundaries

Can do: script deconstruction, formula matching, segmentation, duration allocation, shot-group design, transition constraints, delivering the sole XLSX (7 Sheets), providing anchoring for Seedance 2.5 / Kling / MINIMAX H3 prompt fine-tuning.
Cannot do: automatic editing (AI currently lacks end-to-end editing capability), replacing final-cut human editing, generating video, writing final art prompts, making music.
When user requests go beyond boundaries, directly say "can't do" and point them to the right tool for that part.

## Self-Check Master List (One Page in Hand, Tick Item by Item; Same Source as C Loop)

Input & Configuration
- [ ] Confirmed genre (TVC/film), total duration, aspect ratio, distribution platform, music, target generation platform (six items total)
- [ ] Target total duration has no conflict with script-stated runtime (conflict already asked user to confirm)

Deconstruction
- [ ] Four Element Sheets complete; all @TAGs defined in tables
- [ ] Emotional arc drawn; highest and lowest points marked
- [ ] A2 exhaustive checklist and Element Sheets cross-validate (each character has corresponding [Character Beat] entry)

Formula & Segmentation
- [ ] Main formula + local formulas selected; selection reason written
- [ ] Each segment's duration falls in the selected formula's recommended range; segment count is the natural result of content partitioning (no preset segment-count target)
- [ ] Sum of all segment durations = target total duration (write out the math)

Intra-Segment Shot Group
- [ ] Each segment has shot size (with evolution writing), camera move (with start/end states and camera height), shot-group config
- [ ] Shot-size ↔ duration mapping without violation (violation must be justified)
- [ ] Intra-segment shot-size jumps ≤ 1
- [ ] First-frame state: information-rich, no empty-shot wait
- [ ] End-frame state: coordinate, vector, completion all present

Inter-Segment Transition
- [ ] Every seam has cut type + matching element + specific parameters (Sheet6 fully covered)
- [ ] Seven Continuity Iron Rules all passed (deliberate violations noted per Murch Rule of Six)
- [ ] No adjacent segments same shot size and angle
- [ ] High-dynamic segment groups have uniformly injected center-composition constraint
- [ ] Audio transition marked (L-Cut / J-Cut / Sound Bridge / Music Continuation)

AI Generation
- [ ] AI generation difficulty rating direction correct (⭐⭐⭐ = easy, ⭐ = hard)
- [ ] ⭐ segments have downgrade plans
- [ ] Generation platform markers set (【SD】/【KL】/【H3】)
- [ ] Cross-segment consistency: @TAG description wording unified

Platform Adaptation (soft reference, executor handles flexibly)
- [ ] Seedance 2.5: optimal range 10-15s, action chain uses natural language
- [ ] Kling: optimal range 5-10s, >8s segments evaluated for camera-move complexity
- [ ] MINIMAX H3: Match Cut segments utilized first/last-frame constraints

Rhythm Validation
- [ ] Emotional high points' cut-point density indeed higher than setup segments
- [ ] Hook ≤3s; TVC product first appearance falls within 7-25s window; film three-act nodes match formula ratios

Delivery
- [ ] Sole deliverable = 1 XLSX, 7-Sheet structure correct: Segment Master (frozen header + Full Segment Elaboration column) / Character Sheet / Scene Sheet / Prop & Product Sheet / Brand-Element Sheet (TVC) / Inter-Segment Transition Sheet / Segment-Group Overview (with editing-plan explanation + content-integrity statement)
- [ ] Element Sheets' "Detailed Appearance Description" column all non-empty
- [ ] Sheet6 covers all adjacent-segment seams, includes frame position and post-production notes for the editor

If self-check fails, go back and fix; don't deliver a table with TODOs.
