---
name: cine-score-composer
description: >
  Film Scoring Skill — director communication + script analysis + Suno/Udio AI
  music prompt generation.
  Use this skill WHENEVER the user wants to compose, design, or commission original
  music/score for any visual narrative: film, short video, animation, ad, game
  cinematic, theatrical production, podcast intro, or documentary. The skill runs a
  structured 3-round "Spotting Session" dialogue with the director (11 soul-asking
  questions covering anti-references, sonic world-building, narrative arc & climax
  strategy), then analyses the script along 5 dimensions (emotional curve, character
  leitmotif, narrative structure, psychological time, sonic world), and finally outputs
  a complete film-score brief with scene-by-scene Suno/Udio prompts.
  Trigger keywords (English): film score, film music, movie soundtrack, scoring a
  script, suno prompt for film, udio prompt, cinematic underscore, theme music,
  leitmotif design, background music for video, AI film score, spotting session.
  Trigger keywords (Chinese): 影视配乐, 电影配乐, 配乐方案, 主导动机, 情绪配乐,
  Suno 提示词, Udio 提示词, AI 配乐, 背景音乐, 主题曲设计, 角色主题, 配乐提示词,
  spot session, spotting session, 剧本配乐.
  Do NOT use this skill for: sound design only (no music), stock music library
  search, audio mixing/mastering, or generic music theory questions.
---

# CINE SCORE COMPOSER — Film Scoring Skill (Complete Merged Version)

> Frees the director from "musical-terminology paralysis." Packages the industry's top-tier workflow (Spotting Session simulation + 5-dimension script analysis + Suno prompt generation) into an LLM conversation.
>
> **This file is the single-file complete version**, merging the SKILL.md with 6 references + 1 template, with no content loss. The recipient only needs a single .md file to use the complete skill.

---

## Contents

1. [When to Trigger](#when-to-trigger)
2. [Inputs / Outputs](#inputs--outputs)
3. [End-to-end Workflow (7 Stages)](#end-to-end-workflow-7-stages)
4. [Stage 1: Script Analysis — 5-Dimension Coarse Analysis](#stage-1-script-analysis--5-dimension-coarse-analysis)
5. [Stages 2-4: 11-Question SOP for Director Communication](#stages-2-4-11-question-sop-for-director-communication)
6. [Stage 5: Score Plan Generation](#stage-5-score-plan-generation)
7. [Stage 6: Suno/Udio Prompt Generation](#stage-6-sunoudio-prompt-generation)
8. [Stage 7: Output score-brief-template](#stage-7-output-score-brief-template)
9. [Anti-Pattern Warnings (G4 Built-in Self-Check)](#anti-pattern-warnings-g4-built-in-self-check)
10. [Appendix A: Communication SOP Complete Version](#appendix-a-communication-sop-complete-version)
11. [Appendix B: Core Score-Design Methodology](#appendix-b-core-score-design-methodology)
12. [Appendix C: Suno/Udio Prompt Templates](#appendix-csunoudio-prompt-templates)
13. [Appendix D: Script Analysis Framework](#appendix-d-script-analysis-framework)
14. [Appendix E: Master & Studio Reference Library](#appendix-e-master--studio-reference-library)
15. [Appendix F: Anti-Patterns and Edge Cases](#appendix-f-anti-patterns-and-edge-cases)
16. [Appendix G: Score Brief Output Template](#appendix-g-score-brief-output-template)

---

## When to Trigger

When the user's request hits any of the following scenarios, use this skill:

| Scenario | Trigger keywords (examples) |
|------|------------------|
| Want to score a script / storyboard | "Score this script", "design score for my short film" |
| Need Suno/Udio prompts | "suno prompt for this scene", "give me an AI score prompt" |
| Design character themes | "Design a leitmotif for the villain", "character theme song" |
| Full-cut score plan | "film score plan", "complete film score brief", "score brief" |
| Genre-specific scoring positioning | "How to score my thriller?", "sci-fi underscore tips" |

**Not applicable**: pure sound design (SFX only), score copyright queries, mixing/mastering, pure music theory Q&A.

---

## Inputs / Outputs

**Inputs**:
1. **Script / screenplay** (required) — text format; can be a complete screenplay, story outline, scene-by-scene dialogue, or scene description
2. **Director / user replies** (communication stage) — answers to the 11 core questions

**Output**: a structured `score-brief-template`, including:
1. Project meta info + acoustic worldview + character theme library + scene-by-scene score sheet + emotional-extreme design + **Suno/Udio prompt pack** + follow-up workflow suggestions

---

## End-to-end Workflow (7 Stages)

```
[User Input Script]
    ↓
Stage 1: Script Analysis → 5-dimension coarse analysis → preliminary JSON
    ↓
Stage 2: Round-1 communication (3 questions) → Anti-Reference + Temp + POV
    ↓
Stage 3: Round-2 communication (4 questions) → physical texture + boundary + taboo + extreme
    ↓
Stage 4: Round-3 communication (4 questions) → character secret + time + coverage + polarity
    ↓
Stage 5: Score-plan generation → type paradigm + technique combination + character motif
    ↓
Stage 6: Suno prompt generation → per-scene English prompt
    ↓
Stage 7: Output score-brief-template.md → deliver to user
```

---

## Stage 1: Script Analysis — 5-Dimension Coarse Analysis

Immediately executed parallel analysis after reading the script, producing `script-analysis.json`:

### Dimension 1: Scene List
- Split scenes (`SC-01` through `SC-N`); each scene records: duration (min) / location / day-night / INT-EXT
- Mark "turning points" (Scene Transition / Plot Twist / Climax)

### Dimension 2: Character List
- Main characters + supporting characters + villains + key objects/locations
- Per character: first appearance scene / dialogue proportion / relationship network (enemy/ally/lover/family)

### Dimension 3: Coarse Emotional Curve
- Per scene, label: **primary emotion** (fear / love / anger / hope / despair / tension / relief / surprise) + **intensity** (0-10)
- Identify 3-5 key anchors: valley / rise-start / first climax / twist / ultimate extreme

### Dimension 4: Narrative Structure
- Identify script genre: sci-fi / thriller / romance / epic / animation / game / ad / documentary
- Match narrative model: Three-Act Structure / Hero's Journey 12 stages / Save the Cat 15 beats

### Dimension 5: Subtext Clues
- Per scene, characters' "unspoken" inner states (requires LLM inference)
- Decides downstream Score POV (subjective hallucination / God's-eye view / environment breathing)

**Full methodology**: see Appendix D

---

## Stages 2-4: 11-Question SOP for Director Communication

**Core principles** (from "How to Communicate with Directors.docx" and video #14 Johnny Buchanan's Guildhall course):
> "The cardinal sin is to open with 'what style would you like?' — that question exposes amateurism."
> "The power of music also lies in the absence of music." (Williams)

Three rounds of progressive deep-digging; after each round update `script-analysis.json`:

### Round 1: Reverse Mine-Sweep (3 questions)

| Q | Core purpose | Mandatory |
|---|---------|------|
| **Q1 Anti-Reference** — "What film must this absolutely NOT sound like? What instrument / style do you hate most?" | Cut 80% of wrong directions | ✅ |
| **Q2 Temp Track stance** — "Did the editor lay down a Temp Track? Did you fall in love with it, or is it just there to lock timing?" | Decide "legal variant" vs "complete reverse" | ✅ |
| **Q3 Score POV** — "Is the music an outside observer (God's-eye view), an auditory hallucination inside the protagonist's mind, or the environment itself breathing?" | Decide ASMR / spatial reverb / foley | ✅ |

### Round 2: Acoustic World-Building (4 questions)

| Q | Core purpose | Mandatory |
|---|---------|------|
| **Q4 Physical Texture** — "What's the wall / floor / air texture of the spaces where the story happens?" | Decide timbral family (metal / wood / glass / dirt) | ✅ |
| **Q5 Sound-Picture Boundary** — "Should score and ambience be strictly separate, or mutually devouring?" | Decide Stems organization strategy | Optional |
| **Q6 Sound Taboos** — "Are some instruments banned in this world (e.g., dystopian bans brass)?" | Provoke creativity through limitation | Optional |
| **Q7 Emotional Extreme** — "At the film's climax, do you want an aural barrage, or sudden vacuum (dead silence)?" | Decide Wall-to-Wall vs. anti-climax | ✅ |

### Round 3: Narrative Arc & Psychological Time (4 questions)

| Q | Core purpose | Mandatory |
|---|---------|------|
| **Q8 Character Subconscious Subtext** — "What psychological trauma or secret is the protagonist hiding the whole time?" | Decide the score's "dark thread" | ✅ |
| **Q9 Time Perception** — "In the most tense segment, should the audience feel time accelerating wildly or freezing / distorting?" | Decide Shepard Tone / Polyrhythm / Sub Drop | Optional |
| **Q10 Score Coverage** — "Like *Dune* — Wall-to-Wall, or like *Succession* — heavy silence?" | Decide density gradient | ✅ |
| **Q11 Emotional Polarity** — "Is the core emotion 'hope under oppression' or 'undercurrent beneath beauty'?" | Decide harmonic mode | Optional |

**Full SOP + answer-parsing rules**: see Appendix A
**Fast path**: When the director proactively gives clear preferences (e.g., "I want Nolan-style epic but no BRAAAM"), skip the relevant questions and jump straight to Stage 5.

---

## Stage 5: Score Plan Generation

Follow this decision tree to retrieve techniques from the knowledge base:

```
Script genre
  ├─ Sci-fi / cyberpunk → A3 paradigm: Modular Synth + Glitch + Sub-bass + Metal Resonance
  ├─ Psychological thriller → A3 paradigm: Polyrhythm + Harmonic Stasis + Octatonic
  ├─ A24 horror → A3 paradigm: Infrasound <20Hz + Foley alienation + Waterphone + Reverse Reverb
  ├─ Epic / Nolan-style → A3 paradigm: Shepard Tone + Wall of Sound + BRAAAM + Pipe Organ
  ├─ Animation / comedy → A3 paradigm: Mickey Mousing + jumpy staccato + Celesta + Glockenspiel
  ├─ Star Wars / superhero → A3 paradigm: Leitmotif network + Williams major sixth + shared-variant
  └─ Game loop → A3 paradigm: 16-32 bar Loop + Vertical Layering + Middleware
  ↓
Per scene, look up D5 emotion→technique mapping → output scene-score combination
  ↓
Per main character, look up D2/D3 instrumentation-mode → output Leitmotif Bible
```

**Full technique / instrumentation / mode / rhythm dictionaries**: see Appendix B

---

## Stage 6: Suno/Udio Prompt Generation

### Standard Prompt Fields (most → least important)

```
[Genre/Sub-genre], [Primary Mood], [Tempo BPM], [Key/Mode],
[Orchestration/Instruments], [Era/Reference Tracks],
[Vocal or Instrumental], [Spatial/Treatment], [Dynamics], [Special Techniques]
```

### Field Details

| Field | Value range | Description |
|------|---------|------|
| **Genre** | cinematic orchestral / cinematic hybrid / ambient drone / synthwave / horror underscore / psychological thriller score | Main genre |
| **Primary Mood** | tense / melancholic / hopeful / ominous / epic / intimate / eerie / triumphant / mysterious | Mood |
| **Tempo BPM** | 60-180 (score 60-120, action films up to 140+) | Tempo |
| **Key/Mode** | C minor / D dorian / F lydian / A octatonic / Bb diminished | Tonality and mode |
| **Orchestration** | See D2 instrumentation dictionary, choose 3-5 core instruments | Instrumentation |
| **Era/Reference** | "in the style of Hans Zimmer, Interstellar" | Reference |
| **Vocal/Instrumental** | **Film score almost always instrumental** | Mandatory |
| **Spatial** | wide stereo / binaural / immersive / granular texture / reverb-heavy / close-miked | Spatial |
| **Dynamics** | crescendo / decrescendo / sustained / wall-to-wall / sparse | Dynamic curve |
| **Special Techniques** | shepard tone / polyrhythm / prepared piano / granular synthesis / tape saturation | Special techniques |

### Per-Scene Templates and Auto-Generation Logic

**Full template library**: see Appendix C

### Platform Limits & Compensations

| Limitation | Compensation |
|------|------|
| Duration ≤ 4 min | Split into 90-second prompt segments and stitch |
| Hit points uncontrollable | Add "sync point at MM:SS, hit on downbeat" to prompt |
| Random vocal lyrics | Force `instrumental` field |
| Low instrumentation precision | Split into 3-4 stem prompts, mix in DAW |
| Silence cannot be generated | Explicitly state "sparse, dramatic silences" |

---

## Stage 7: Output `score-brief-template`

7-chapter structured document (Markdown); full template in Appendix G:

1. **Project meta info** — title / duration / genre / platform / budget / style baseline
2. **Acoustic worldview (World Brief)** — physical texture / boundary determination / taboo list / Anti-Reference
3. **Character theme library (Leitmotif Bible)** — each main character 1-2 motif fragments + mode + instrumentation
4. **Emotional arc & scene-by-scene score sheet** — tabulated: scene # / duration / emotional intensity / dominant emotion / recommended techniques / Hit Point / Suno Prompt ID
5. **Emotional extremes & "no-music" design** — 3-5 extremes + anti-climax plan
6. **Suno/Udio prompt pack** — full-cut theme + per-scene + backups
7. **Delivery & iteration guide** — Spotting checklist / Temp Track pitfalls / Stems split / mixing suggestions

---

## Anti-Pattern Warnings (G4 Built-in Self-Check)

Before final output, the skill self-checks:
1. ✅ Does it include at least 1 Anti-Reference? (If not, prompt to add)
2. ✅ Is there a Silence Spot marked? (Wall-to-Wall must be marked)
3. ✅ Does each core character have a motif? (Missing → prompt to complete)
4. ✅ Are the prompt fields complete? (genre/mood/tempo/instrumental)
5. ✅ Did it avoid abstract emotion words? ("beautiful" "sad" → concrete techniques)
6. ✅ Does it give Stems / mixing follow-up suggestions?

Full anti-patterns and edge cases: see Appendix F

---

## Relationship with Existing Skills

| Skill | Use | Relationship |
|-------|------|------|
| `cinedance-v4` | Seedance video prompt | Complementary — generates picture + score |
| `acting-system` | Character performance | Complementary — character consistency + score theme |
| `lira-image-prompts` | Image prompt | Unrelated |
| `higgsfield-pipeline` | AI video pipeline | Complementary — score can be AI-generated |

---

## References (Further Reading)

This merged version already contains all content. For further study, the original materials were:
- Local reference docx: `影视配乐知识库.docx`, `如何和导演沟通.docx` (author's private research notes, not included)
- 30 YouTube tutorial video summaries: `youtube_research/summaries/ALL_30_VIDEOS_SUMMARY.md` (author's private research notes, not included)
- Detailed design PRD (721 lines, author's private draft, not included)

> **Recipients do not need to bring these files to use this skill.** The skill is self-contained; all knowledge has been integrated into this .md.

---

# Appendix A: Communication SOP Complete Version

## Standard Workflow for Director Communication (Spotting Session SOP)

> **Sources**: local `如何和导演沟通.docx` + 30 YouTube videos covering Johnny Buchanan (Guildhall Logic course), Guy Michelmore (BBC SO Discover), Daniel Pemberton (Project Hail Mary), Andrew Gerlicher (Wolverine short film), etc.
>
> **Core principle**: "The cardinal sin is to open with 'what style would you like?'" — that question exposes amateurism; directors can't describe what they want in musical terms. A pro composer should dig for intent like "a psychologist + a sound architect."

## Overview

The whole communication is divided into **3 rounds, 11 core questions in total**. After each round, update `script-analysis.json`.

| Round | Purpose | # of Questions | Output |
|------|------|--------|------|
| Round 1 | Reverse mine-sweep, lock forbidden zones | 3 | Anti-Reference + Temp Track + POV |
| Round 2 | Build acoustic worldview | 4 | Physical texture + boundary + taboo + extreme |
| Round 3 | Anchor narrative and time | 4 | Character secret + time perception + coverage + polarity |

**Fast path**: If the director proactively mentions clear preferences (e.g., "I want Nolan-style epic, but no BRAAAM"), skip the relevant questions and go directly to Stage 5.

## Round 1: Reverse Mine-Sweep (Anti-Reference Discovery)

### Q1 — Auditory Lightning Rod (Mandatory)

> **"What film must this absolutely NOT sound like? What instrument / style do you hate most?"**

**Design logic**: Most directors can't accurately describe what they want, but they can precisely describe what they dislike. This question cuts 80% of wrong directions and avoids being overturned wholesale later.

**Answer-parsing rules**:
- **Names a film** → extract its composer and genre tags; add to Anti-Reference blacklist
  - Example: "No Hans Zimmer" → flag: avoid industrial electronic / BRAAAM / Shepard Tone / Wall of Sound
  - Example: "No Harry Potter" → flag: avoid Celesta / Williams themes / jumpy staccato
- **Lists instruments** (e.g., "no brass") → parse as "sound taboo," affecting the D2 instrumentation dictionary
- **Says "don't know / no idea"** → default to A24 / Hans Zimmer / Howard Shore anti-climax variants, to avoid clichés
- **Keyword capture**: "no," "hate," "absolutely not," "sounds like that awful XX"

**Typical Anti-Reference list** (for reference):
- Hans Zimmer's "BRAAAM" industrial style
- John Williams's Wagnerian heroic themes
- Howard Shore's choir-dominated Middle-earth style
- Howard Shore / John Williams's classic Hollywood orchestration
- Modern R&B / Hip-Hop scoring
- Piano four-hands / classical-miniature route

### Q2 — Real Stance on Temp Track (Mandatory)

> **"Did the editor lay down a reference track (Temp Track)? Did you fall in love with it, or is it just there to lock timing?"**

**Design logic**: The editor usually lays down existing music during rough cut. The composer must distinguish:
- **Temp Love**: Director loves this music → need a "legal variant" (extract rhythm / emotional essence, change melody to avoid copyright)
- **Temp Hate**: Just a placeholder → score character must be the complete opposite of the Temp Track
- **No Temp**: Skip this question

**Answer-parsing rules**:
- "Like / that's the feeling" → flag Temp Love → embed the Temp Track's BPM / mood / instrumentation tags into the Suno prompt
- "Don't like / just a placeholder" → flag Temp Hate → must explicitly write "opposite" in the design, e.g., Temp is quiet piano → design must include "industrial percussion + Drone" for contrast
- "No Temp" → skip
- "Conflicted" (love and hate) → ask them to clarify "love the rhythm or the mood?", and proceed as Temp Love but with rewrite latitude

### Q3 — Score POV (Mandatory)

> **"In this story, is the music an outside observer (God's-eye view), an auditory hallucination inside the protagonist's mind, or the environment itself breathing?"**

**Design logic**: Decides ASMR close-mic feel vs. grand spatial reverb vs. physical foley. These three POVs correspond to entirely different score languages.

**Answer-parsing rules**:

| Choice | Recommended techniques |
|------|---------|
| **God's-eye view** (Omniscient) | Grand spatial reverb / minimalist texture / observer-style choir / Doric mode |
| **Subjective hallucination** (Subjective) | ASMR close-mic / micro-friction / distorted timbre / Shepard Tone / Polyrhythm |
| **Environmental breathing** (Environmental) | Foley-as-melody / space-as-instrument / quantized foley / Drone |
| **Multiple** | Give the score-occupation ratio for each POV (e.g., "70% subjective hallucination + 30% environmental breathing") |

**Typical scenarios**:
- Romance monologue segment → subjective hallucination
- Wartime macro perspective → God's-eye view
- Psychological thriller "dangerous-person tracking" segment → environmental breathing

## Round 2: Acoustic World-Building

### Q4 — Physical Texture (Mandatory)

> **"What's the wall / floor / air texture of the primary spaces where the story happens? (Rusted steel? Damp dirt? Sterile glass? Damp wood? Cold metal?)"**

**Design logic**: 2020s modern scoring philosophy emphasizes "the score must grow inside the film's physical space." The instrumental timbre must bond with the scene texture.

**Texture-to-instrument mapping table** (answer → recommendation):

| Physical texture | Recommended instruments |
|---------|---------|
| **Metal / steel / industrial** | Waterphone (friction metal) / Crystal Baschet / Glockenspiel / metal resonance |
| **Damp dirt / wood / forest** | Wooden percussion / water-droplet granular synth / long spatial reverb / double bass pizzicato |
| **Sterile glass / hospital / lab** | High-frequency synth / Celesta / Glockenspiel / high-frequency piano / sparse bells |
| **Fabric / domestic / intimate** | String harmonics / sul ponticello / breath-whispered vocals |
| **Water / ocean / underwater** | Water-droplet granular synth / Glass Harmonica / celesta + water texture |
| **Concrete / abandoned space / bunker** | Long-reverb samples / industrial percussion / Sub-bass / Infrasound |
| **Desert / extraterrestrial** | Granular synth / shaker / low-frequency Drone / Ondes Martenot |

**Multi-scene answer**: Handle separately per scene when switching prompts.

### Q5 — Sound-Picture Boundary (Optional)

> **"Do you want the ambience (Foley/Ambience) and score to be strictly separate, or mutually devouring, blended into one?"**

**Design logic**: Modern high-end thriller (A24 style) usually requires the boundary to dissolve; commercial films usually keep them strictly separate. Both choices correspond to completely different Stem organization.

**Answer-parsing rules**:
- **Strictly separate** → Score exported by Stems alone (FX not mixed into Score); Suno prompt explicitly says "cinematic score, separated from ambience"
- **Blended** → Score Stem reserves a Foley / ambience layer; Suno prompt adds "organic texture, foley-blended, blurred boundary"
- **Boundary drift** → Mark in the emotional curve where it fuses and where it separates

### Q6 — Sound Taboos (Optional)

> **"Are any instruments or timbres forbidden in this world? (E.g., pre-industrial age bans brass; dystopian bans synth)"**

**Design logic**: Provoke creativity through limitation; force extreme substitute timbres.

**Answer-parsing rules**: Once the user ticks these, those instruments do not appear in recommendations; use substitutes instead:

| Forbidden instrument | Substitute |
|---------|---------|
| Brass banned | Bone flute / vocal roar / rough string scraping / Sub-bass |
| Synth banned | Pipe organ / Glass Harmonica / Ondes Martenot |
| Vocals banned | MIDI wind / woodwind air noise / sampled blown |
| Electronic drums banned | Real drum kit / wooden percussion / body percussion |
| Piano banned | Celesta / Glockenspiel / Harpsichord |
| Violin banned | Mid-cello / mid-viola / woodwind |

### Q7 — Emotional Extreme Strategy (Mandatory)

> **"At the film's climax, do you want an aural barrage, or sudden vacuum (dead silence)?"**

**Design logic**: Modern cinema is extremely fond of "anti-climax acoustic design" — cutting all sound at the worst death / disaster moment, leaving one heavy breath or tinnitus. The psychological shock far exceeds a traditional orchestral tutti.

**Answer-parsing rules**:
- **Barrage** → Crescendo + Wall of Sound + BRAAAM + Crash Cymbals
- **Dead silence** → Dead Silence + one breath / Tinnitus Effect / Infrasound reverb
- **Contrast** → In the emotional curve, explicitly mark "begin contracting N seconds before climax"

**Typical case** (video #3 Interstellar): When Cooper decides to leave his daughter for the black hole, the music isn't a majestic orchestra — it stops, leaving a breath.

## Round 3: Narrative Arc & Psychological Time

### Q8 — Character Subconscious Subtext (Mandatory)

> **"What psychological trauma or secret is the protagonist hiding the entire film?"**

**Design logic**: Picture and dialogue lie, but the score cannot lie. The composer needs to write a dark thread for the character's "subconscious" — outwardly smiling and social, the score hints at murderous intent through a Sub-bass pulse or dissonant harmonics.

**Answer-parsing rules**: Map the secret to a Leitmotif or Drone texture:

| Secret type | Recommended techniques |
|---------|---------|
| **Trauma** | Prepared piano / granular synthesis freeze / tape degradation / Tape Saturation |
| **Murderous intent** | Sub-bass pulse + dissonant harmonics / diminished 7th chords |
| **Secret love / attachment** | Minimalist single-note Drone + ultra-narrow stereo / ASMR close-mic |
| **Identity split** | Octatonic scale + two variants of the same theme |
| **Death omen** | Dies Irae kinship + Reverse Reverb |
| **Multiple secrets** | Allocate independent motifs for each protagonist (see D8 character-motif mapping) |

### Q9 — Time Perception (Optional)

> **"In the most tense / climax segment of the film, do you want the audience to feel time 'accelerating wildly' or 'freezing / distorting'?"**

**Design logic**: Shepard Tone creates "forever ascending" infinite anxiety; Polyrhythm creates the displaced "something is wrong" feel; Sub Drop + silence creates a "time-fall" shock.

**Answer-parsing rules**:

| Choice | Recommended techniques |
|------|---------|
| **Accelerating wildly** | 120+ BPM / sixteenth-note staccato / electronic pulse / accelerating Crescendo |
| **Frozen / distorted** | Shepard Tone / Ostinato / Polyrhythm (5/8 vs 4/4) / Drone / slow Crescendo |
| **Time stopping** | Dead Silence + single heartbeat / Tinnitus |
| **Time falling** | Sub Drop (long sustained tone + pitch slide + silence) |
| **Jumping** | Mark the start of "accelerating segments" and "frozen segments" in the emotional curve |

**Typical case** (video #3 Interstellar): Zimmer uses pipe organ with "tic-tac" ticks to materialize the time distortion of "hours on the surface vs. 23 years off-planet."

### Q10 — Score Coverage Strategy (Mandatory)

> **"Do you want the score to be like *Dune* — Wall-to-Wall, or like *Succession* — heavy silence?"**

**Design logic**: Wall-to-Wall score covers 90%+ of the film's time, sustaining tension through continuous low-end pulses; the silence strategy lets silence itself become a weapon. Johnny Buchanan's Guildhall Logic course emphasizes "the power of music also lies in the absence of music."

**Answer-parsing rules**:
- **Wall-to-Wall** → Prompt adds "wall-to-wall score, continuous underscore, ostinato bass pulse"
- **Heavy silence** → Prompt adds "sparse, selective scoring, dramatic silences"
- **Mixed** → Distribute by scene emotional intensity: full at climax, sparse in everyday segments

**Typical cases**:
- *Dune*, *Dunkirk* → 90% Wall-to-Wall
- *Succession*, *Halloween* (reboot) → Long stretches of silence, sudden burst

### Q11 — Emotional Polarity (Optional)

> **"Is this film's core emotion closer to 'hope under oppression' (like *Chernobyl*), or 'undercurrent beneath beauty' (like *American Beauty*)?"**

**Design logic**: Decides the harmonic mode's "light-dark" base. Lydian is the brightest, Yoda's theme exclusive; Doric is neutral, the Force exclusive; Phrygian is dark, reserved for villains and dark moments.

**Answer-parsing rules**:

| Choice | Harmonic-mode plan |
|------|-------------|
| **Hope under oppression** | Minor base + Major resolution / Lydian mode accents / slow Crescendo |
| **Undercurrent beneath beauty** | Major base + dissonant harmonies / Polyrhythm displacement / Sub-bass pulse |
| **Dystopia** | Octatonic + diminished 7th + Harmonic Stasis |
| **Fairy tale / fantasy** | Mixolydian + major-sixth leaps (Williams signature) + bells / celesta |
| **Epic / heroic** | Major home key + brass & choir + Wall of Sound |
| **Tragedy** | Minor + Dies Irae kinship + Solo Cello |

## Total Answer-Parsing Rules

- **Priority**: Anti-Reference answers have the highest priority (mine-sweeping);
- **Conflict handling**: e.g., "no brass" but also "need oppression" → automatically recommend Sub-bass + vocal roar as substitute;
- **Unclear answer**: Mark as "to be clarified," generate two versions (Version A assumes X, Version B assumes Y), let director pick;
- **Keyword-trigger library**: Maintain keyword → action map (e.g., "suffocation" → Shepard Tone; "intimate" → ASMR; "epic" → pipe organ + BRAAAM).

## Full-Flow Example (Fictional User Replies)

```
User: "I want a modern psychological thriller, about a 30-year-old female doctor in a sterile hospital"

Skill Round 1:
Q1 Anti-Reference:
  → "I absolutely don't want the sentimental cello from Grey's Anatomy"
  → Flag: avoid long cello solo / emotional strings
Q2 Temp Track:
  → "Editor laid down Hildur Guðnadóttir's Chernobyl, I love it"
  → Flag: Temp Love → preserve Drone + foley-as-melody + dissonant harmonics
Q3 POV:
  → "I want the audience to feel they're inside her head"
  → Flag: subjective hallucination → ASMR / micro-friction / distorted timbre

Skill Round 2:
Q4 Physical texture:
  → "Hospital corridor, sterile white walls, fluorescent lights, glass"
  → Flag: sterile glass → Celesta / Glockenspiel / high-frequency synth
Q5 Sound-picture boundary:
  → "I want the medical-equipment sound mixed with the score"
  → Flag: blended → foley-blended boundary
Q6 Sound taboos:
  → "Don't want brass"
  → Flag: brass banned → switch to Sub-bass + woodwind multi-notes + reverse reverb
Q7 Emotional extreme:
  → "I want the climax to suddenly go dead silent, only the hospital equipment's beeping"
  → Flag: anti-climax dead silence → Dead Silence + breath / beeping

Skill Round 3:
Q8 Character subconscious:
  → "She's been hiding that she misdiagnosed and killed a patient"
  → Flag: trauma → prepared piano + granular synthesis freeze + tape degradation
Q9 Time perception:
  → "I want the audience to feel time stretching very long during the scariest segment"
  → Flag: frozen distorted → Shepard Tone + 5/8 Polyrhythm
Q10 Score coverage:
  → "Quiet first half, dense second half"
  → Flag: mixed → sparse first half, Wall-to-Wall second half
Q11 Emotional polarity:
  → "Hope under oppression"
  → Flag: minor base + Lydian mode accents
```

Then enter Stage 5 score-plan generation + Stage 6 Suno prompt generation.

---

# Appendix B: Core Score-Design Methodology

> **Sources**: local `影视配乐知识库.docx` + 30 YouTube tutorial videos (especially Johnny Buchanan's Guildhall Logic course, Christian Henson's Spitfire Audio Orchestral Programming, Andrew Gerlicher's Wolverine short-film practice, Jaime Altozano's Star Wars / Harry Potter / Interstellar analysis).
>
> This file is the consolidation of "technique + instrumentation + mode + rhythm" four dictionaries + emotion-technique mapping table; the skill invokes them in Stage 5.

## D1 — Techniques Dictionary

| Technique | Definition | Use case | Typical example |
|------|------|----------|----------|
| **Leitmotif** | Assign a dedicated melody to a dominant element; hint at change through variation | Character / location / concept spanning the film | Williams's entire Star Wars saga / Sondheim's *Sweeney Todd* |
| **Mickey Mousing** | Strict sync of music to on-screen action (foley-like scoring) | Comedy / animation / exaggerated drama | *Steamboat Willie* (origin 1928) / Harry Potter magic scenes |
| **BRAAAM** | An extremely low sustained tone instantly creates grand oppression | Epic / action / suspense reveal | *Inception* "Time" / *The Dark Knight* |
| **Ostinato** | A fixed figure repeated; strings use "short notes + repeated rhythmic pattern" | Tension / sustained tension / transit | *Jaws* two bass voices / *Dune* rhythmic substrate |
| **Wall-to-Wall** | Score covers 90%+ of the time, with continuous low-end pulse | Modern commercial film tension sustain | Nolan blockbusters / Marvel blockbusters |
| **Polyrhythm / Metric Modulation** | Picture in 4/4 + instruments in 5/8 or 7/8, displacing | Psychological thriller / displacement feel | Britell's *Succession*: classical + hip-hop broken beat |
| **Harmonic Stasis** | At emotional climax, stay dissonant, no resolution | Psychological paralysis / dissociation | *Succession* climax segments |
| **Dovetailing** | Similar instruments interleaved | String / woodwind voice transitions | Clarinet-Clarinet-Flute-Flute vs Flute-Flute-Clarinet-Clarinet |
| **Octave Doubling** | Melody duplicated at the octave | Thicken thematic line | V1+V2 upper octave / Cello+Bass octave |
| **Counterpoint / Canon** | Two independent melodic lines in question-answer counterpoint | Fill main-melody gaps | Cello late entry imitating theme (Canon-like) |
| **By-cord** | Both hands each play one note (F/G stacked) | Minimalist effect | Piano miniatures / heroic solo |
| **Hocketus** | Melody passed syllable-by-syllable between voices | Ritual feel / complex rhythm | "Duel of the Fates" opening choir |
| **Shepard Tone** | Stacked octaves creating an infinite ascending illusion | Ultimate anxiety / time distortion | *Dunkirk* / *Oppenheimer* |
| **Sub Drop** | Long sustained tone + pitch slide + silence | Trailer energy-fall impact | Trailer music classic / *Kitty Cats* villain |
| **Call and Response** | Theme in dialogue between two characters | Establishing character relationship | *Project Hail Mary* Grace & Rocky |
| **Meter Change** | Sudden meter switch (5/4 → 4/4 → 2/4) | "Bullet time" weightlessness feel | *Kitty Cats* villain playing with yarn |
| **Reverse Reverb** | Reverse reverb for supernatural feel | Horror / supernatural / memory | *Hereditary* / *The Shining* |
| **Octatonic Scale** | Octatonic scale, produces diminished 7th | Bitonality / complex character | Vader "Imperial March" skeleton / Kylo-Rey mirror |
| **Dies Irae** | Medieval death plainchant as death leitmotif | Death omen / tragedy | Berlioz *Symphonie Fantastique* codified it; Sondheim's *Sweeney Todd* |
| **Williams Major Sixth Signature** | Major-sixth leap + specific harmonic patterns | Exotic / love / romance | Leia / Luke-Leia / Han-Leia / Marion |
| **ASMR Micro-Acoustics** | Extremely close-miked recording (breath / lip-teeth / key-press) | Extreme intimacy / morbid attachment | *Dune* alien vocal whisper |
| **Infrasound (<20Hz)** | Extremely low-frequency synth / pipe-organ bass, below conscious hearing | Anti-climax / invisible threat | *Halloween* reboot / *Dune* sandworm |
| **Tone Cluster** | Dissonant harmonic cluster | Psychological paralysis / dissociation | Extreme form of Harmonic Stasis |
| **Octatonic Mirror** | Same theme flipped upside down | Twin / opposing characters | Kylo descending octave vs. Rey ascending octave |
| **Foley Quantization (Foley-as-Melody)** | Environmental sounds (clocks / counters / motors) pitch-mapped + rhythm-quantized | Psychological thriller / horror | *Oppenheimer* nuclear-countdown / *Tenet* breathing |

## D2 — Orchestration Dictionary

### Strings
- **Timbral characteristics**: from extremely bright (violin high) to extremely deep (contrabass low). Capable of legato / pizzicato / spiccato / tremolo / con sordino
- **Use cases**: The substrate of nearly every genre
- **Doubling effects**:
  - Cello + Bass octave doubling → low-frequency thickness
  - V1 + V2 upper octave → main melody brightening
  - Violin + Viola + Cello three-layer stack → epic strings base
  - Pizzicato + long tone → rhythmic substrate
- **Typical combinations**: Cello + Bass octave / Horn + Cello "chocolate midrange"

### Brass
- **Timbral characteristics**: French horn warm, trombone heroic, tuba oppressive, trumpet brilliant
- **Use cases**: Epic / villain / climax
- **Doubling effects**:
  - French horn + cello → "chocolate midrange" filler
  - Trombone + synth Sub-bass → BRAAAM effect
  - Tuba extreme low range → invisible threat (Infrasound)
- **Note**: Brass over-blown becomes brassy; maintain warmth

### Woodwinds
- **Timbral characteristics**: flute bright, oboe lyrical, clarinet neutral, bassoon warm / eerie
- **Use cases**: Fairy tale / lyrical / thriller
- **Doubling effects**:
  - Solo Bassoon → humorous Stravinsky nod
  - Woodwind main melody + bassoon / low woodwind in "Q&A counterpoint" → solves breath-breaking points
  - Woodwind staccatissimo → rhythmic accents
- **Extended techniques**: Multiphonics / Air Noise / breath without tone

### Percussion
- **Timbral characteristics**: From timpani / orchestral drums (epic) to wood block / body percussion (experimental) to electronic drum machine (modern)
- **Use cases**: Nearly all genres
- **Doubling effects**:
  - crash cymbal transition → segment switch
  - wood block group + Steve Reich style → experimental minimalism
  - human voice drum machine → "you can't tell what instrument it is"

### Keys / Piano
- **Timbral characteristics**: Acoustic piano (warm) / Celesta (fairy-tale) / Glockenspiel (magic) / Prepared Piano (eerie)
- **Use cases**: Heroic themes / fairy tales / experimental
- **Doubling effects**:
  - Prepared Piano + cello → horror sound field (*Hereditary*)
  - Celesta + strings → magic feel (*Harry Potter*)
  - Glockenspiel + woodwind long tones → "magic wand" moment

### Synth / Electronic
- **Timbral characteristics**: From subtractive synth (pure) to modular (Glitch) to granular (organic) to Sub-bass (oppressive)
- **Use cases**: Modern sci-fi / cyberpunk / psychological thriller
- **Doubling effects**:
  - Modular Synth CV random voltage → Glitch + bioelectric feel
  - Granular Synthesis freeze → fragmented memory / hallucination
  - Sub-bass + distortion → invisible threat

### Voice
- **Timbral characteristics**: From pure voice (romantic) to breath-whisper (ASMR) to roar (horror) to choir (epic) to body percussion (experimental)
- **Use cases**: All genres
- **Doubling effects**:
  - Voice + synth → cyber AI awakening
  - Choir + pipe organ → religious / epic
  - Breath + ultra-narrow stereo → voyeuristic / intimate

### Non-Standard Sources
- **Crystal Baschet / Glass Harmonica / Ondes Martenot / Waterphone / friction metal** → unspeakable / alien / divine / horror
- **iPhone leaky-faucet sampling** → self-made "instrument" (Daniel Pemberton trick)
- **Body percussion / Knee slap** → experimental / minimalist (*Project Hail Mary*)
- **Spatial recording (bunker / nuclear-reactor hall)** → space-as-instrument

## D3 — Harmony & Mode Dictionary

| Mode / Harmony | Emotional effect | Use cases |
|-----------|----------|----------|
| **Major** | Bright / victory / hope | Heroic theme, finale resolution |
| **Minor** | Sorrow / contemplation / introspection | Tragedy, memory, solo |
| **Lydian (raised 4th)** | Brightest / magical / exotic | Yoda / Death-Star destruction / magic |
| **Dorian (natural minor raised 6th)** | Neutral / heroic | Force-exclusive / neutral hero |
| **Mixolydian (lowered 7th)** | Rock / rustic / exotic | Celtic / Western |
| **Phrygian (lowered 2nd)** | Spanish / dark / oppressive | Villain / dark moments |
| **Locrian (lowered 2nd and 5th)** | Unstable / suspense | Horror / thriller |
| **Octatonic** | Bitonality / unstable | Vader skeleton / diminished 7th / complex characters |
| **Diminished 7th** | Tension / mystery / unresolved | Suspense reveal / villain |
| **Tone Cluster** | Dissonant / detuned / psychological paralysis | Harmonic Stasis / dissociation |
| **By-cord** | Minimalist | Piano miniatures / heroic solo |
| **Fifth + Tenth (left hand)** | Classical / brass-friendly | Epic orchestration base |
| **Major-sixth leap** | Exotic / love / romance | Williams signature |

**Greek mode ordering (bright → dark)**: Lydian > Major > Dorian > Mixolydian > Minor > Phrygian > Locrian

## D4 — Rhythm Dictionary

| Rhythm pattern | BPM range | Use cases |
|--------|----------|----------|
| **Sub Drop + silence** | Any | Trailer-fall impact |
| **Ultra-slow Drone** | 0-60 BPM | Oppression / suffocation |
| **Ostinato repetition** | 60-90 BPM | Sustained tension |
| **Alberti Bass** | 80-100 BPM | Classical accompaniment / heroic everyday |
| **Sixteenth-note staccato** | 120+ BPM | Tension / chase |
| **5/8 displaced Polyrhythm** | 90-110 BPM | Psychological thriller |
| **7/8 Polyrhythm** | 90-120 BPM | Unease / imbalance |
| **Meter Change (5/4→4/4→2/4)** | 80-120 BPM | Bullet time |
| **Hocketus interlocking rhythm** | 100-130 BPM | Ritual / complex rhythm |
| **Triplet subdivision + waltz** | 90-120 BPM | "Fear and curiosity" balance (*Harry Potter*) |
| **Suckback + Hit** | Any | Trailer segment switch |
| **Riser + Fade In** | Any | Segment introduction |
| **End Drone sustained tone** | Any | Segment atmosphere base |

## D5 — Emotion → Technique Combinations Mapping Table

> **Core lookup table**: When generating scene scores in Stage 5, first lock in the target emotion, then look up the table in reverse.

| Target emotion / scene | Recommended technique combination | Reference case |
|--------------|--------------|----------|
| **Extreme anxiety / paranoia / time pressure** | Mechanical foley quantization + Shepard Tone + 5/8 displaced pulse + Polyrhythm | *Dunkirk*, *Succession* |
| **Psychological trauma / memory dissociation / hallucination** | Lo-Fi tape degradation + Granular freeze + Prepared Piano + Octatonic | *Chernobyl*, *Hereditary* |
| **Unspeakable fear / alien / divine** | Infrasound <20Hz + wind multi-note roar + Reverse Reverb + Waterphone | *Arrival*, *Dune* sandworm |
| **Extreme intimacy / morbid attachment / voyeurism** | ASMR close-mic + minimalist single-note Drone + ultra-narrow stereo + Binaural | *Dune* alien vocal whisper |
| **Cyber alienation / AI awakening / machine failure** | Modular Synth CV + metallic resonance filter + Glitch + Distorted Sub-bass | *Mr. Robot*, *Blade Runner* |
| **Catastrophe / fatalism / anti-climax** | Dead Silence + one breath / Tinnitus Effect + Infrasound reverb | *Arrival* alien ship |
| **Hope / victory** | Lydian mode + Major resolution + Crescendo + pipe organ + choir | *Interstellar* "No Time for Caution" |
| **Heroic choice (light / dark)** | Same-source leitmotif (Major vs Minor variants) + Octatonic + Williams major sixth signature | Star Wars Anakin/Vader |
| **Magic / fairy tale / whimsy** | Celesta + Glockenspiel + Williams major sixth + jumping string staccato + choir | *Harry Potter*, *Edward Scissorhands* |
| **Epic war** | BRAAAM + Wall of Sound + pipe organ + industrial percussion + brass stack + Crescendo | *Inception*, *Dune* |
| **Suspense / unsolvable** | Shepard Tone + Drone + Polyrhythm + Harmonic Stasis + 5/8 displacement | *Tenet*, *Oppenheimer* |
| **Animated comedy** | Mickey Mousing + jumping rhythm + string staccato + bells + brass with comical melody | Disney classics / Pixar |
| **Romantic love** | Williams major sixth + string legato + piano high register + Solo Cello + French horn high register | Luke-Leia / Marion |
| **Death omen** | Dies Irae kinship leitmotif + diminished 7th + Polyrhythm + mirror inversion | *Sweeney Todd* |
| **Memory / flashback** | Lo-Fi tape saturation + music box + vinyl crackle + long reverb + 4-pitch sample | *Manhattan*, *Midnight in Paris* |
| **Loneliness / vulnerability** | Solo Cello + piano high register + breathy flute + minimalist Drone + silence | *Her*, *Lost in Translation* |
| **Threat / oppression** | Low brass + Sub-bass + synth Sub + Infrasound + long sustained tone | Vader Imperial March |
| **Game loop scene** | 16-32 bar loop + continuous subtle variation + Middleware trigger + Vertical Layering | *The Last of Us* |

## D6 — Four Principles of Score-Segment Design (Synthesized from 30 Videos)

From Johnny Buchanan's Guildhall Logic course and Andrew Gerlicher's practice:

1. **Mood / Tone First**: Set the whole film's Mood / Tone before starting orchestration
2. **Silence Spot Priority**: Short films average 90% of the time has music; Silence Spots stand out most — mark the silent places first
3. **Hit Point Classification**: **Hard Hit** (accent 2-3 frames precisely synced to picture change) vs **Soft Hit** (transitions don't need precise alignment); Mickey Mousing mostly used in comedy
4. **Authenticity Principle**: Real-performance extremely difficult fast runs sound "too clean" in sample libraries — acceptable as background texture, but not as harmonic core

## D7 — "High Density vs Silence" Comparison

From Daniel Pemberton (Guy Michelmore has similar views):

| High Density (Wall-to-Wall) | Heavy Silence |
|---------------------|----------|
| Suits: TV series / action / thriller | Suits: drama / indie / psychological scenes |
| 22-min episode = 22-min score | Climax bursts, daily segments silent |
| Asset reuse: record all bullet time / sting / reverse once | Silence is a weapon; immediate silence after Death Sting |
| Example: *Kitty Cats* (Guy Michelmore) | Example: *Project Hail Mary* (Daniel Pemberton) |

---

# Appendix C: Suno/Udio Prompt Templates

## Suno / Udio AI Music Platform Prompt Templates

> **Sources**: local `影视配乐知识库.docx` emotion-mapping dictionary + 30 YouTube video technique summaries.
>
> This file defines the standard Suno (v3.5/v4) and Udio platform prompt structure, 10 per-scene templates, auto-generation logic, platform limits & compensations.

## E1 — Standard Field Structure

```
[Genre/Sub-genre], [Primary Mood], [Tempo BPM], [Key/Mode],
[Orchestration/Instruments], [Era/Reference Tracks],
[Vocal or Instrumental], [Spatial/Treatment], [Dynamics], [Special Techniques]
```

### Field Details

| Field | Example values | Description |
|------|---------|------|
| **Genre** | cinematic orchestral / cinematic hybrid / ambient drone / synthwave / horror underscore / psychological thriller score | Main genre + modifier |
| **Primary Mood** | tense / melancholic / hopeful / ominous / epic / intimate / eerie / triumphant / mysterious | Mood keywords |
| **Tempo BPM** | 60-180 (score 60-120, action films up to 140+) | Precise number |
| **Key/Mode** | C minor / D dorian / F lydian / A octatonic / Bb diminished | Tonality and mode |
| **Orchestration** | solo cello + piano + strings + brass stabs + taiko | Pick 3-5 core instruments |
| **Era/Reference** | "in the style of Hans Zimmer, Interstellar" | Reference composer / film |
| **Vocal/Instrumental** | **Film score almost always instrumental** | Mandatory to avoid AI random vocals |
| **Spatial** | wide stereo / binaural / immersive / granular texture / reverb-heavy / close-miked | Spatial treatment |
| **Dynamics** | crescendo / decrescendo / sustained / wall-to-wall / sparse | Dynamic curve |
| **Special Techniques** | shepard tone / polyrhythm / prepared piano / granular synthesis / tape saturation | Special-technique terminology |

## E2 — 10 Per-Scene English Templates

### Template 1: Tense Chase
```
Cinematic hybrid orchestral, intense and urgent, 140 BPM, D minor,
pulsing synth bass, driving ostinato strings, industrial percussion,
brass stabs, in the style of Hans Zimmer Inception BRAAAM,
instrumental, wide stereo with reverb, wall-to-wall sustained,
polyrhythmic 5/8 against 4/4, sub drop at climax.
```

### Template 2: Intimate Dialogue
```
Cinematic chamber music, warm and tender, 72 BPM, F major,
solo cello with piano accompaniment, soft legato strings,
delicate pizzicato, in the style of Nicholas Britell Moonlight,
instrumental, close-miked with room reverb, gentle crescendo,
subtle counterpoint between cello and violin.
```

### Template 3: Epic Battle
```
Cinematic orchestral hybrid, epic and triumphant, 128 BPM,
C minor to E major, full brass section, massive string ensemble,
war drums, pipe organ, choir with held notes,
in the style of Howard Shore Lord of the Rings Helm's Deep,
instrumental, immersive Dolby Atmos spatial,
massive crescendo with sub drop finale, octave doubling throughout.
```

### Template 4: Psychological Thriller
```
Cinematic ambient drone, eerie and unsettling, 60 BPM,
A octatonic with diminished chords, shepard tone ascending,
prepared piano with metal screws, granular synthesized cello,
in the style of Hildur Guðnadóttir Chernobyl,
instrumental, binaural panning with infrasound,
sustained tension, harmonic stasis, reverse reverb swells.
```

### Template 5: Romantic Love
```
Cinematic orchestral, tender and longing, 76 BPM,
G major with Lydian touches, solo violin melody,
French horn harmonics, harp arpeggios, soft string pads,
in the style of John Williams Princess Leia's Theme,
instrumental, intimate close-miked, gentle dynamic swells,
Williams major sixth leaps as signature motif.
```

### Template 6: Elevated (A24) Horror
```
Cinematic horror underscore, dread-inducing and unnatural,
variable tempo with 5/8 polyrhythm, F Phrygian with tone clusters,
waterphone metallic resonance, breath sounds, sub-bass pulse,
prepared piano string scrapes, in the style of
Colin Stetson Hereditary, instrumental, ultra-close miking,
infrasound 18Hz drone underneath, continuous creepy texture.
```

### Template 7: Sci-Fi Cyberpunk
```
Cinematic synthwave hybrid, futuristic and dystopian,
110 BPM, A minor with bitcrushed textures, modular synth sequences,
metallic resonance, glitch stutters, distorted sub-bass,
in the style of Mac Quayle Mr. Robot, instrumental,
binaural spatial with surround movement,
polyrhythmic sequences, tape degradation effects.
```

### Template 8: Animation / Comedy
```
Cinematic orchestral comedy, playful and whimsical, 120 BPM,
C major with Mixolydian, Mickey Mousing string pizzicato,
xylophone and glockenspiel, light woodwind staccato,
in the style of Danny Elfman, instrumental,
bright close-miked with light reverb,
rhythmic hits syncing to action, jumpy string spiccato.
```

### Template 9: Game Loop
```
Cinematic game score loop, atmospheric and adaptive, 100 BPM,
16-bar seamless loop, layered strings with synth pulse,
distant choir pad, sparse percussion hits,
designed for vertical layering with multiple intensity tiers,
in the style of Gustavo Santaolalla Last of Us,
instrumental, cross-fade loop points with no clicks,
smooth zero-crossing transitions.
```

### Template 10: Memory / Flashback
```
Cinematic nostalgic underscore, wistful and faded, 70 BPM,
Eb major with Lo-Fi treatment, music box melody,
warm string pads with tape saturation, vinyl crackle underneath,
solo piano arpeggios, in the style of Jon Brion Eternal Sunshine,
instrumental, warm reverb with bit-crushed character,
gentle dynamic swells, nostalgic distance.
```

## E3 — Auto-Generation Logic (From Script Analysis to Prompt)

**Input**: script-analysis output (emotional curve + character motif + scene texture + genre)

### Generation Flow (9 steps)

1. **Determine Genre**: based on genre + reverse narrative → pick 1 main Genre + 1-2 modifiers
2. **Determine Mood**: extract each scene's primary mood from the emotional curve
3. **Determine Tempo**: mapped from emotional intensity
   - Intensity 0-3 → 60-80 BPM
   - Intensity 4-6 → 80-100 BPM
   - Intensity 7-10 → 120+ BPM
4. **Determine Key/Mode**: mapped from character motif
   - Hero → Lydian / Major
   - Villain → Phrygian / Octatonic
   - Neutral → Dorian
   - Complex character → Octatonic
5. **Determine Orchestration**: pick 3-5 instruments from scene texture + type paradigm
6. **Determine Reference**: pick 1-2 references from type paradigm + master library
   - e.g.: Hans Zimmer + Hildur Guðnadóttir
   - e.g.: John Williams + Danny Elfman
7. **Determine Spatial**: chosen from spatial analysis
   - Indoor → close-miked
   - Outdoor → wide stereo
   - Inner monologue → binaural
8. **Determine Dynamics**: chosen from coverage strategy
   - Wall-to-Wall → wall-to-wall sustained
   - Heavy silence → sparse
   - Anti-climax → sub drop at climax
9. **Determine Techniques**: pick 1-3 special techniques from emotion-technique mapping

## E4 — Platform Limits & Compensations

### Suno Limits

| Limit | Compensation strategy |
|------|---------|
| **Generation time limit** (usually 30s-4min) | Output multiple short prompts for user to stitch; mark segment-splice point suggestions |
| **Vocals uncontrollable** | Force `instrumental`; if user needs vocals, generate a vocal stem specifically |
| **Limited realism** | Accept the "fake" and write for it (simplified orchestration, breathing space); or use real sample libraries |
| **Limited mixing space** | Platform doesn't do Dolby Atmos; output stems for user to do spatial layout in DAW |
| **Harsh loop points** | Provide zero-crossing fade / loop tail suggestions |
| **Brand / copyright risk** | Direct input of "John Williams" may be refused; replace with style description ("in the style of late-Romantic Hollywood leitmotif composer") |
| **Coarse emotional control** | "tension" cannot precisely control intensity; use specific technique combinations ("polyrhythmic 5/8 + shepard tone + sub drop") |
| **Cannot generate "silence"** | AI tends toward wall-to-wall; explicitly say "sparse scoring, dramatic silences, ostinato only" in prompt |
| **Multi-instrument layering difficult** | Complex orchestration easily simplified; split into 3-4 stem prompts, mix in DAW |
| **Cannot precisely hit points** | AI doesn't perceive picture; mark in prompt "sync point at 0:30, hit on downbeat" |
| **Same prompt multiple generations inconsistent** | Same input different output | Prompt user to generate multiple times and pick the best; provide variant prompts |

### Udio vs Suno Differences

| Dimension | Suno v3.5/v4 | Udio |
|------|---------------|------|
| Max duration | ~4min | ~4min (extendable) |
| Instrumentation precision | Medium | Medium (slightly better) |
| Vocal control | Weak | Slightly stronger |
| Prompt character limit | 200 | More relaxed |
| Commercial license | Pro / Premier tier | More flexible |
| Recommended scenario | Style draft | Refined scoring |

**Best practices**:
- Same prompt: generate in Suno first, switch to Udio if not satisfied
- Keep prompts in English (both platforms support); do not use Chinese
- Control prompt length 80-200 words (too short = insufficient info, too long = truncated)

### Compensation Strategies (Comprehensive)

1. **Multiple generations, pick the best**: Suno generates 2-4 variants per generation; pick the closest
2. **DAW secondary mix**: import AI-generated stems into Logic Pro / Cubase / Reaper
3. **Sample-library substitution**: use real sample libraries (Spitfire / BBC SO) to redo key themes
4. **Mix engineer participation**: AI generates "drafts"; final human mix engineer does spatial layout and Hit-Point placement
5. **Segment stitching**: splice multiple 90-second segments into a complete score

## E5 — Prompt Quality Self-Check Checklist

After the final prompt generation, the skill self-checks the following 6 items:

1. ✅ Length 80-200 words
2. ✅ Includes `instrumental` field (avoid AI random vocals)
3. ✅ At least 1 mood word + 1 instrument + 1 BPM + 1 reference
4. ✅ At least 1 special-technique term for expressiveness
5. ✅ Avoid abstract words ("beautiful", "sad"); prefer concrete techniques ("diminished 7th", "ostinato strings")
6. ✅ Do not directly quote a composer's real name as "in the style of" suffix (avoid copyright rejection); use style description instead

## E6 — Template Usage Examples (Director Reply → Prompt)

### Example 1: User Scenario = Modern Psychological Thriller + Hospital

**User reply**:
- Q1 Anti-Reference: Don't want the sentimental cello from Grey's Anatomy
- Q2 Temp: Editor laid down Hildur Guðnadóttir's Chernobyl; I love it
- Q3 POV: Subjective hallucination
- Q4 Texture: Sterile glass
- Q7 Extreme: Sudden dead silence
- Q8 Subtext: Misdiagnosed a patient to death

**Auto-generated prompt**:
```
Cinematic ambient thriller underscore, anxious and claustrophobic,
72 BPM, A octatonic with diminished chords,
close-miked granular synthesized cello, prepared piano with metal screws,
glass harmonica with high frequency resonance, sub-bass drone underneath,
in the style of late-Romantic Hildur Gudnadottir,
instrumental, binaural panning with infrasound,
sparse scoring with dramatic silences,
reverse reverb swells, harmonic stasis, tape saturation,
Hedwig's-theme chromatic minor motifs.
```

### Example 2: User Scenario = 90-min Thriller + Rainy Town

**User reply**:
- Q1 Anti-Reference: Don't want Hans Zimmer industrial BRAAAM
- Q2 Temp: No Temp
- Q3 POV: God's-eye view
- Q4 Texture: Damp wood, dirt
- Q7 Extreme: Anti-climax dead silence
- Q10 Coverage: Sparse first half, dense second half

**Auto-generated prompt** (opening scene):
```
Cinematic orchestral hybrid, melancholic and restrained,
68 BPM, D minor with Dorian touches,
solo cello with sul ponticello bowing, wooden percussion,
rain texture with granular synthesis, soft string harmonics,
in the style of late-Romantic psychological thriller composer,
instrumental, wide stereo with hall reverb,
sparse underscore with ostinato bass pulse,
polyrhythmic 5/8 against 4/4 picture, reverse reverb swells,
no brass, no percussion crescendo.
```

---

# Appendix D: Script Analysis Framework

> The 5-dimension parallel analysis immediately executed by the skill in Stage 1 after receiving the script.
> Output `script-analysis.json`, driving subsequent Stage 5 score plan + Stage 6 Suno prompts.

## Dimension 1: Scene List

### Goal
Split the script into the smallest scoreable units (Scene / Beat), each unit independently numbered.

### Execution Steps

1. **Scene splitting**
   - Split by script Scene / Beat
   - Each unit independently numbered `SC-01`, `SC-02`, ..., `SC-N`
   - Mark scene duration (minutes/seconds, derived from rough cut minute-count)

2. **Scene metadata**
   - **Location**: indoor / outdoor / virtual / abstract
   - **Day-Night**: day / night / dusk / dawn
   - **Material**: metal / wood / glass / dirt / water / concrete / fabric
   - **Acoustic environment**: quiet / noisy / noisy environment with music overlay

3. **Key-event marking**
   - **Scene Transition**: scene switch triggers emotional turn
   - **Plot Twist**: plot reversal
   - **Climax**: emotional extreme
   - **Silence Spot**: silence candidate (where contrast is strongest)

### Output Format

```json
{
  "scenes": [
    {
      "id": "SC-01",
      "duration_min": 3.5,
      "location": "Hospital corridor",
      "time_of_day": "night",
      "material": "glass",
      "acoustic_env": "quiet_hospital",
      "events": ["opening", "character_intro"],
      "is_silence_spot": false
    }
  ]
}
```

## Dimension 2: Character List

### Goal
Extract main characters + supporting characters + villains + key objects / locations, and analyze their musical characteristics.

### Execution Steps

1. **Character identification**
   - Main characters (named + substantial screen time)
   - Supporting characters (named + minor screen time)
   - Villains (opposing relations)
   - Key objects / locations (can serve as Leitmotif subjects)

2. **Character musical characteristics** (3 elements per character)
   - **Mode preference**: hero → Major/Lydian; villain → Minor/Phrygian/Octatonic; complex character → Dorian/Mixolydian
   - **Rhythmic characteristic**: fast / slow / irregular
   - **Instrument signature**: e.g., Vader theme's "Imperial March" uses low brass; Leia theme's high French horn; Rey theme & Kylo theme's mirrored octave leaps

3. **Williams interval-signature mapping**

   | Interval signature | Meaning | Case |
   |---------|------|------|
   | **Major-sixth leap** | Exotic / love / romance | Leia / Luke-Leia / Han-Leia / Marion |
   | **Fourth** | Hero / Force | Luke / Qui-Gon / Rey / Force |
   | **Fifth leap** | Heroic leap | Superman theme / Gondor / Luke |
   | **Minor sixth** | Neutral / ambiguous | Anakin / Padmé theme opening |
   | **Octatonic** | Bitonality / complex | Vader / Kylo / Rey mirror |
   | **Same-source variant** | Hero & villain can share motif opening | Anakin ↔ Vader |

4. **Motif matrix output**
   - Character × Motif × Appearance-scene table

### Output Format

```json
{
  "characters": [
    {
      "id": "CHAR-01",
      "name": "Dr. Sarah Chen",
      "role": "protagonist",
      "first_scene": "SC-01",
      "dialogue_pct": 35,
      "motif": {
        "interval_signature": "major_sixth_leap",
        "mode": "D_minor_with_Lydian_touches",
        "instrumentation": "solo_cello_with_glass_harmonica",
        "hidden_secret": "she misdiagnosed a patient"
      }
    }
  ]
}
```

## Dimension 3: Coarse Emotional Curve

### Goal
Convert the script into a visualized "emotional intensity curve" (y-axis = emotional intensity 0-10, x-axis = time / scene).

### Execution Steps

1. **Per-scene labeling across 4 sub-dimensions**
   - **Primary emotion** (fear / love / anger / hope / despair / surprise / tension / relief / unknown)
   - **Emotional intensity** (0-10, decimals allowed)
   - **Emotional polarity** (positive / negative / ambiguous)
   - **Turning-point marking** (scene transition / plot twist / climax)

2. **Generate curve chart**
   - Use ASCII or markdown table (8-level scale + arrow direction)
   - Example:
     ```
     Intensity
     10 |          ╱╲
      8 |    ╱╲   ╱  ╲
      6 |   ╱  ╲ ╱    ╲   ╱
      4 |  ╱    ╳      ╲ ╱
      2 | ╱              V
      0 └────────────────────→ time
        SC-01 ... SC-N
     ```

3. **Identify key nodes**
   - **Emotion Peak**: film's highest intensity (typically 8-10)
   - **Emotion Valley**: film's lowest point (typically 0-2)
   - **Twist**: where emotion direction suddenly turns
   - **Silence Spot**: silence candidate (where contrast is strongest)

### Intensity → Score Density Mapping

| Intensity | Score density |
|------|---------|
| 0-3 | Silence / Drone / ASMR |
| 4-6 | Ostinato + single melodic layer |
| 7-8 | Complete texture |
| 9-10 | Full forces + brass + choir |

### Output Format

```json
{
  "emotional_curve": [
    {
      "scene_id": "SC-01",
      "primary_emotion": "tension",
      "intensity": 3.0,
      "polarity": "negative",
      "is_transition": false,
      "is_climax": false
    }
  ],
  "anchors": {
    "peak": "SC-08",
    "valley": "SC-04",
    "twists": ["SC-06", "SC-12"]
  }
}
```

## Dimension 4: Narrative Structure

### Goal
Translate the script's "setup-development-turn-conclusion" into score-segment structure.

### Common Narrative-Model Identification

#### Classic Three-Act
- **Setup**: establish world / character
- **Confrontation**: conflict unfolds
- **Resolution**: conflict resolved

#### Hero's Journey 12 Stages
1. Ordinary World
2. Call to Adventure
3. Refusal
4. Mentor
5. Crossing Threshold
6. Tests
7. Approach
8. Ordeal
9. Reward
10. Road Back
11. Resurrection
12. Return

#### Save the Cat 15 Beats
1. Opening Image
2. Theme Stated
3. Setup
4. Catalyst
5. Debate
6. Break into Two
7. B Story
8. Fun and Games
9. Midpoint
10. Bad Guys Close In
11. All Is Lost
12. Dark Night of the Soul
13. Break into Three
14. Finale
15. Final Image

### Score-Segment Mapping

| Narrative beat | Score strategy |
|---------|---------|
| Opening Image | Opening main melody, introducing world-view timbral signature (physical texture reply) |
| Theme Stated | Protagonist motif first appears clearly |
| Midpoint | Emotional turning point, Leitmotif modulation or variation |
| All Is Lost | Emotional extreme (may use anti-climax dead silence) |
| Finale | Crescendo explosion or return of theme |

### Output Format

```json
{
  "narrative_structure": {
    "model": "save_the_cat",
    "beats": [
      {
        "beat_name": "Opening Image",
        "scene_id": "SC-01",
        "score_strategy": "introduce_world_with_physical_material_signature"
      }
    ]
  }
}
```

## Dimension 5: Subtext Clues

### Goal
Identify each scene's characters' "unspoken" inner states, providing basis for Score POV decisions.

### Execution Steps

1. **Subtext extraction**
   - Per scene, ask: "What is the character thinking but not saying?"
   - This is LLM-inferred, not directly written in the script

2. **Subtext → Score-strategy mapping**

| Subtext type | Recommended score strategy |
|-----------|-------------|
| **Surface smile + inner murderous intent** | Sub-bass pulse + dissonant harmonics |
| **Surface calm + inner panic** | ASMR micro-friction + ultra-narrow stereo |
| **Surface everyday + inner trauma flashback** | Prepared Piano + Granular freeze |
| **Surface dialogue + inner secret love** | Solo Cello + Solo Viola counterpoint |
| **Surface combat + inner despair** | Dead Silence + single heartbeat |

3. **POV decision**
   - God's-eye view: score as observer
   - Subjective hallucination: score burrows into character's mind
   - Environmental breathing: score is part of the scene itself

### Output Format

```json
{
  "subtext": [
    {
      "scene_id": "SC-01",
      "surface_event": "doctor walks through hospital corridor",
      "subtext": "she is replaying the misdiagnosis moment in her head",
      "score_strategy": "ASMR subjective POV with granular synthesis"
    }
  ]
}
```

## Dimension 5 (Supplement): Time Perception

> This part can also serve as a separate dimension, or be merged into subtext.

### Identify Time-Distortion Scenes

| Time type | Scene examples |
|---------|---------|
| **Accelerating wildly** | Chase, combat, elevator fall |
| **Frozen / distorted** | Interrogation, near-death, hallucinatory, flashback |
| **Time stopping** | Major decision moment, bullet time |
| **Time falling** | Jumping off a building, explosion, ticking bomb |
| **Memory / flashback** | Flashback shots, dream |

### Time-Acoustic Solution Library

| Time type | Recommended techniques |
|---------|---------|
| **Accelerating wildly** | 120+ BPM, sixteenth-note staccato, accelerating Crescendo |
| **Frozen / distorted** | Shepard Tone (infinite-ascending illusion), Ostinato repetition, Polyrhythm (5/8 vs 4/4 displacement) |
| **Time falling** | Sub Drop (long sustained tone + pitch slide + silence segment) |
| **Time stopping** | Dead Silence + single heartbeat / tinnitus |
| **Memory / flashback** | Lo-Fi tape saturation + 4-pitch sample + music-box timbre + vinyl noise |

## Dimension 6 (Supplement): Spatial / World-View Score (Sonic World Mapping)

### Goal
Translate scene physical texture into instrument and timbre choices.

### Texture-to-Instrument Mapping

| Physical texture | Recommended instruments |
|---------|---------|
| **Metal / steel / industrial** | Waterphone / Crystal Baschet / friction metal / Glockenspiel |
| **Damp wood / forest** | Wooden percussion / double-bass pizzicato / woodwind air noise |
| **Sterile glass / hospital** | High-frequency synth / Celesta / high-frequency piano / sparse bells |
| **Dirt / sand** | Granular synthesis / shaker / low-frequency Drone |
| **Water / ocean / underwater** | Water-droplet granular synth / Glass Harmonica / celesta + water texture |
| **Concrete / abandoned space** | Long-reverb samples / industrial percussion / Sub-bass |
| **Fabric / domestic** | String harmonics / sul ponticello / whispered vocals |

### Spatial-Audio Strategy
Label each scene's sound-field type → Dolby Atmos layout → Binaural adaptation:
- Indoor → close-miked
- Outdoor → wide stereo
- Inner monologue → binaural
- Immersive environment → immersive

### Suno Prompt Application
Embed "recorded in [material] reverb, spatial, [room type]" field into each scene prompt.

## Comprehensive Output Example

```json
{
  "scenes": [...],
  "characters": [...],
  "emotional_curve": [...],
  "narrative_structure": {...},
  "subtext": [...],
  "time_perception": [...],
  "sonic_world": [...]
}
```

**This JSON is the input to Stage 5 (Score Plan Generation) + Stage 6 (Suno Prompt Generation).**

## Anomalous-Path Handling

- **Script too short or missing** → Request user to complete or provide an outline; offer "outline-based generation" mode
- **User refuses to answer communication questions** → Use default template (default Anti-Reference = A24 / default POV = subjective hallucination / default texture = concrete)
- **AI platform generation fails** → Auto-adjust prompt (lower complexity, switch to more mainstream instruments); provide 3 regeneration rounds
- **Niche genre** (e.g., silent film / VR / interactive drama) → Trigger specialized sub-workflows

---

# Appendix E: Master & Studio Reference Library

> **Sources**: local `影视配乐知识库.docx` master-and-studio chapter + 30 YouTube video practice references.
>
> The skill invokes this in Stage 5/7 when outputting "Suno prompt Reference field" and "director-communication aesthetic alignment."

## I. Famous Hollywood Film-Scoring Masters

### John Williams
- **Representative works**: *Star Wars*, *Harry Potter*, *Schindler's List*, *Jurassic Park*, *Jaws*, *Taken*, *E.T.*, *Superman*
- **Style**: Late-Romantic classical synthesis
- **Core techniques**:
  - **Leitmotif**: dedicated melodies for specific characters / locations / concepts, varied across the film
  - **Williams Major Sixth signature**: Major-sixth leap + specific harmonic patterns = marker for exotic / love / romance
  - **Octatonic**: Vader's *Imperial March* skeleton
  - **Hocketus**: "Duel of the Fates" opening choir
  - **Celesta**: Hedwig's Theme signature timbre
- **Typical cases**:
  - Star Wars: `Anakin ↔ Vader` same-source variant (first two notes shared)
  - Harry Potter: three "magic themes" share the same mode/harmonic family → Voldemort and magic are "same-source"
  - Princess Leia: high French horn register (avoids Wagnerian heroic-ization, gains lyricism)
- **Communication reference example**: "Like Williams's early Star Wars, but use Octatonic instead of Dies Irae"

### Hans Zimmer
- **Representative works**: *Interstellar*, *Dune*, *The Dark Knight*, *Inception*, *Tenet*, *Dunkirk*, *The Lion King*, *Gladiator*
- **Style**: The king of commercial-blockbuster scoring; high rhythmic and dramatic tension
- **Core techniques**:
  - **BRAAAM** (trombone + synth bass + French horn extreme low sustained tone): rampant since *Inception*
  - **Wall of Sound** (violins pencil-tapping bodies + double-bass hand-slap + percussion + orchestra + back-to-mic female reverb + blown-not-sounding winds)
  - **Pipe Organ**: chosen as *Interstellar*'s core instrument
  - **Tic-tac**: violin tapping body + double bass hand-slap + percussion = auditory time-symbol
  - **Tic-Tac / industrial percussion**: materializes time distortion
  - **Shepard Tone** creates infinite anxiety
- **Typical cases**:
  - *Interstellar*: pipe organ + Bootstrap Paradox
  - *Dune*: custom vocals and industrial sound effects
- **Communication reference example**: "Zimmer-style industrial rhythm, but use strings instead of synth, avoid BRAAAM"

### Howard Shore
- **Representative works**: *The Lord of the Rings* trilogy, *The Hobbit*
- **Style**: Modern application of Wagnerian operatic thinking
- **Core techniques**:
  - Race-specific motif networks (elves / dwarves / hobbits / humans)
  - Heavy use of choir and special instruments (tin whistle, hardanger fiddle)
  - Large orchestral forces + epic male choir
- **Typical case**: *Lothlórien* theme (female voice + flute + tin whistle)
- **Communication reference example**: "Like Shore's Hobbit theme, but use Solo Viola + piano instead of choir"

### Danny Elfman
- **Representative works**: *Batman* (1989), *Edward Scissorhands*, *Spider-Man*, *The Nightmare Before Christmas*, *Spellbound*
- **Style**: Gothic fairy-tale style
- **Core techniques**:
  - Bells, celesta, choir
  - Jumping string staccato
  - Eerie, fantastical atmosphere with a touch of childlike innocence
- **Typical case**: *Edward Scissorhands* main melody (jumping strings + woodwind)
- **Communication reference example**: "Elfman's bells + jumping strings + innocent choir"

### Hildur Guðnadóttir
- **Representative works**: *Chernobyl*, *Joker*, *Suffragette*, *Tár*
- **Style**: Texture-based narration replaces melody-based narration; ultimate oppression
- **Core techniques**:
  - **Foley-as-melody** (sampling real nuclear-plant door sounds, radiation detectors)
  - **Drone continuous low-frequency texture** (time-stretch)
  - **Halldorophone** (an instrument she invented, between cello and synth)
  - **Complete de-melodization**
- **Typical case**: *Chernobyl* opening (door sound + Drone + radiation-detector sound)
- **Communication reference example**: "Guðnadóttir-style Drone + foley-as-melody, but preserve a Solo Cello as emotional anchor"

### Ludwig Göransson
- **Representative works**: *Oppenheimer*, *Tenet*, *Black Panther*, *The Mandalorian*
- **Style**: Industrial percussion + foley quantization
- **Core techniques**:
  - **Foley quantization loop** (Geiger counter, clock, train friction → rhythm/bass line)
  - **Pitch-mapping** (mapping environmental sounds to pitch)
  - **Industrial percussion texture**
- **Typical case**: *Oppenheimer* pre-nuclear-blast static noise, footstep sounds, countdown ticks → rhythmic texture
- **Communication reference example**: "Göransson industrial foley quantization, but use woodwinds instead of industrial noise"

### Daniel Pemberton
- **Representative works**: *Project Hail Mary*, *Spider-Man: Into the Spider-Verse*, *Steve Jobs*, *The Bad Guys*
- **Style**: AI-era experimental scoring, self-made instruments
- **Core techniques**:
  - **Self-made sample instruments** (iPhone-recorded leaky faucet → playable instrument)
  - **Non-standard sources** (Crystal Baschet / Glass Harmonica / Ondes Martenot)
  - **Body percussion** (Wells Cathedral School 30 schoolchildren)
  - **Hope Core** (experimental scoring for optimistic themes)
- **Typical case**: *Project Hail Mary* full-cut wood block + human-voice drum machine
- **Communication reference example**: "Pemberton-style self-made instruments + Hope Core, but use Western orchestral instead of Eastern elements"

### Nicholas Britell
- **Representative works**: *Succession*, *Moonlight*, *The Big Short*, *The Departed*, *Kajillionaire*
- **Style**: Classical piano + hip-hop broken beats + Polyrhythm
- **Core techniques**:
  - **Classical piano meets modern hip-hop broken beats**
  - **Polyrhythm** (5/8 vs 4/4)
  - **Harmonic Stasis** (stays dissonant at climax)
- **Typical case**: *Succession* main theme + 5/8 displaced pulse
- **Communication reference example**: "Britell piano + Polyrhythm, but use strings instead of hip-hop broken beats"

### Colin Stetson
- **Representative works**: *Hereditary*, *First Song*, *The Revenant*, *Shutter Island*
- **Style**: Solo-monologue single instrument (solo clarinet / saxophone)
- **Core techniques**:
  - **Extreme extended techniques** (circular breathing, simultaneous multi-notes)
  - **Amplified breathing sounds** (ASMR horror)
  - **Single instrument carries the entire score**
- **Typical case**: *Hereditary* using saxophone + breathing sounds for horror sound field
- **Communication reference example**: "Stetson solo monologue + breathing-sound horror, but use Solo Cello instead of saxophone"

### Jonny Greenwood
- **Representative works**: *There Will Be Blood*, *Phantom Thread*, *Game of Thrones* (partial episodes), *Norwegian Wood*, *Bodyguard*
- **Style**: Minimalism + experimental + classical deconstruction
- **Core techniques**:
  - Dissonant tone clusters
  - Amplified distortion (guitar + distortion)
  - Minimalist single-note texture
- **Typical case**: *There Will Be Blood* main melody (low strings + amplified distortion)
- **Communication reference example**: "Greenwood minimalism + dissonance, but use woodwinds instead of distorted guitar"

## II. Professional Film-Scoring Studios / Companies

### Remote Control Productions (RCP)
- **Background**: A top Hollywood scoring production company founded by Hans Zimmer
- **Characteristics**: Adopts the "studio system" and "team collaboration" model; excels at high-volume, high-industrial-standard commercial-blockbuster scoring
- **Representative works**: Almost all Hans Zimmer works

### Bleeding Fingers Music
- **Background**: A custom scoring company co-founded by Hans Zimmer, Steve Kofsky, and Extreme Music
- **Characteristics**: A "composer collective" bringing together top emerging composers worldwide; focuses on high-end TV series (e.g., *Planet Earth*, *Westworld*) and streaming-platform scoring
- **Style**: Musical-style diversity and experimentation

### Hollywood Scoring
- **Background**: A new-generation music-production and recording-facility company in Los Angeles
- **Characteristics**: Combines innovative technology with traditional Hollywood golden-age recording craft; provides one-stop services from composition and arrangement to large-orchestra live recording

### 月之门音乐 (Moon Gate Music, Chinese representative)
- **Background**: Years of industry background; focuses on customized music creation for games and film/TV
- **Characteristics**: Complete localized scoring industrial workflow

## III. Core Characteristics and Common "Tropes" (Techniques) of Film Scoring

### Leitmotif
- Assign dedicated melodies to core elements; through variation (change tonality, instrumentation, tempo), hint at character psychological shifts or fate turns
- **Origin**: Wagner opera → Williams's modern application

### Mickey Mousing
- Music rhythm strictly synced to on-screen action (footsteps, doors closing, falling)
- Often used in comedy, animation, or scenes needing exaggerated dramatic effect
- **Origin**: *Steamboat Willie* (1928)

### "BRAAAM" Epic-Bass Trope
- A trope rampant since *Inception*; uses trombone, synth bass, or French horn playing extremely low sustained tones
- Instantly creates grand, suspenseful, or apocalyptic oppression

### Emotional Paving and "Wall-to-Wall" Music
- In modern commercial films, score covers nearly the whole film
- Sustains audience tension through continuous low-end pulses (Ostinato), avoiding emotional gaps

### Polyrhythm / Metric Modulation
- Picture in 4/4, instruments in 5/8 or 7/8
- Creates a subconscious suggestion of "something is wrong"
- **Representative**: Britell's *Succession*

### Harmonic Stasis
- At emotional climax that should explode, the score gives no harmonic progression
- Remains on extremely dissonant clusters or a single Drone frequency
- Expresses the character's "psychological paralysis" or "dissociation"

### Williams Major Sixth Signature
- Major-sixth leap + specific harmonic patterns = exotic / love / romance
- Used in Leia / Luke-Leia / Han-Leia / Marion

### Octatonic
- C-D-Eb-F-Gb-Ab-A-B (whole-step / half-step alternation)
- Produces diminished 7th chords; used for bitonality
- **Representative**: Vader's *Imperial March*, Kylo ↔ Rey mirror

### Dies Irae Death Plainchant
- Medieval Catholic requiem chant
- Berlioz's *Symphonie Fantastique* codified it as the "death melody"
- **Representative**: Sondheim's *Sweeney Todd* 13/15 themes derive from Dies Irae

### Shepard Tone
- Stacked-octave scales continuously ascending / descending
- Creates an "always ascending, never released" infinite suspense feel
- **Representative**: *Dunkirk*, *Oppenheimer*

## IV. Supplementary Material Framework Used to Build the Skill

Per the local knowledge base's "to-be-supplemented modules" list:

### Tech Stack and Toolchain
- **DAW**: Logic Pro / Cubase / Reaper / Studio One / Ableton / FL Studio / BandLab / Cakewalk
- **Sample Libraries**: Spitfire Audio / Orchestral Tools / EastWest / BBC SO Discover / Audio Imperia Nucleus / Hans Zimmer Strings
- **MIDI Controllers**: Nektar Impact / M-Audio Oxygen / Native Instruments Komplete Kontrol

### Audio-Visual Language Fundamentals
- Understanding the relationship between "edit rhythm," "shot size," "picture silence" and music
- Mastering the "Hit Point" technique (music accent locked to picture turn point)
- Mickey Mousing vs Soft Hit vs Hard Hit classification

### Industry Workflow Standards
- **Spotting Session** workflow
- **Temp Track** usage and pitfall guide
- **Stems split export standards** (6 buses: Brass/Strings/Synths/Drums/FX Returns/Vocal)

### Copyright and Commercial Legal
- **Buyout vs Royalty**
- **Sync License vs Master Use**
- **AI-era copyright risks**: Suno/Udio commercial-license boundaries

### AI-Assisted Scoring Workflow
- **Suno / Udio** (rapid demo / ambient-sound generation)
- **Demucs / RX 11** (audio separation and reconstruction)
- **Google DDSP / Neural Note / Fadr** (timbre transfer)
- **AI-collaboration vs human-composer boundaries**

---

# Appendix F: Anti-Patterns and Edge Cases

> The skill's built-in "pitfall guide." The G4 self-check module invokes this before final output.

## G1 — Common Mistakes

### M1 — Directly Asking "What Style Do You Want?"
- **Problem**: Exposes amateurism; directors can't answer in musical terms
- **Counter**: Use Anti-Reference reverse mine-sweeping instead (Q1)

### M2 — Imitating Hans Zimmer for Everything
- **Problem**: BRAAAM has become a trope; loses originality
- **Counter**: Use 2-3 different-style combinations from the master library (e.g., "Williams theme + Zimmer timbre + Guðnadóttir foley")

### M3 — Melody Suppressing Dialogue
- **Problem**: Audience can't hear the lines
- **Counter**: Follow the "dialogue-before-music" sub-rule; dialogue scenes use sparse score or process the Stem separately

### M4 — Suno Prompt Only Says "Sad"
- **Problem**: Abstract; generation result uncontrollable
- **Counter**: Replace with concrete techniques ("diminished 7th", "low cello sul ponticello")

### M5 — Whole-Film Wall-to-Wall
- **Problem**: Listening fatigue; silence has no contrast
- **Counter**: Mark Silence Spots; contract before emotional extremes to manufacture contrast

### M6 — Orchestration Stacked Full
- **Problem**: muddy frequency collisions
- **Counter**: Follow "the lower the instrument, the fewer the notes" + EQ cut lows to avoid build-up (cut everything 30-40Hz)

### M7 — No Reverb Leaves Strings "Dry"
- **Problem**: Not epic enough
- **Counter**: Reverb is a cheap tool to make strings bigger and thicker, but don't add it to low-end-heavy instruments

### M8 — Foley Overpowers Music
- **Problem**: Style chaos
- **Counter**: In the sound-picture boundary decision, make clear: foley quantization vs independent score (Q5)

### M9 — No Stems Split
- **Problem**: Mixing engineer can't adjust independently
- **Counter**: Force export of 6 stems (brass/strings/synths/drums/FX returns/vocal), mirror A/B pairs

### M10 — MIDI Quantization Too Rigid
- **Problem**: Sounds mechanical
- **Counter**: Humanize + Velocity automation + manual offsets to align note onsets to rhythm

### M11 — Instrument Range Exceeded
- **Problem**: Performer can't play it
- **Counter**: Real-performance limits (e.g., Violin 1 lowest note G, open string) → re-orchestrate or shift up an octave

### M12 — "Rise of Skywalker"-Style Theme Hijacking (Typical)
- **Problem**: Borrow the emotional weight of a predecessor theme without explaining why this music belongs at this moment
- **Counter**: Each theme notes its "first-appearance scene" and "semantic boundary"
- **Typical errors**:
  - Emperor's theme during a TIE Fighter attack (no one knows the Emperor has returned)
  - Hyperspace jump using Death Star explosion music
  - Redemption theme = Kylo Ren theme with changed harmony
  - Luke lifting X-wing directly cuts Yoda theme

### M13 — Single-Style One-Size-Fits-All
- **Problem**: Whole film same texture
- **Counter**: Johnny Buchanan emphasizes "music and silence are equally important"; must make per-segment "silence decision"

### M14 — Sample Library Abuse
- **Problem**: Logic Pro / BBC SO Discover and other sample libraries' extremely difficult fast runs "sound too clean"
- **Counter**: Acceptable as background texture, but not as harmonic core (Andrew Gerlicher hint)

### M15 — AI Music Copyright Minefield
- **Problem**: Suno/Udio-generated results' commercial-license boundaries, whether remixing is allowed, whether copyrighted training data will be reproduced
- **Counter**: Must verify the platform's latest ToS before delivery

## G2 — Handling When Director's Expression Is Unclear

| User response | Strategy |
|---------|---------|
| **"I don't know, you decide"** | Trigger default template (type paradigm + safe options); provide 2-3 alternative directions |
| **"Like that big XX film"** | Extract that film's composer and characteristics, but warn "avoid direct imitation, make a legal variant" |
| **"The more burning the better"** | Lock intensity 9-10, combine BRAAAM + Wall of Sound + Crescendo |
| **"I want the audience to cry"** | Extract emotional-curve tearjerker points; use Dies Irae kinship + slow Crescendo + Solo Cello |
| **"It needs to sound high-end"** | Push A24 elevated-thriller paradigm (Infrasound + Drone + foley-as-melody + silence) |
| **"A bit more dreamy"** | Add Lydian mode + Celesta + high-frequency synth + long reverb |
| **Multiple conflicting answers** | Mark conflict; prompt user to choose one or compromise |
| **Uses music terminology but wrong** | Correct terminology, but don't mock; use more accurate expression |
| **Only says "I don't want..."** (only taboos) | Reverse-derive "what to want" from the "don't"; provide 2 candidate solutions |
| **Silent over 3 minutes** | Provide progress summary + default options; wait for user choice |

**Analogy-guidance method** (for non-technical directors):
- Don't ask "polyrhythm?" → ask "Do you want the audience to feel time accelerating or freezing?"
- Don't ask "Ostinato?" → ask "Do you want the audience to stay tense the whole time, or do you want breathing room?"
- Don't ask "Leitmotif?" → ask "Does the protagonist need a 'dedicated theme song' in the film?"

**Reverse-question method** (Anti-Reference is usually easier to answer):
- "Which recent film's score do you hate the most?"
- "What instrument do you dislike most?"
- "If this film sounded like [some blockbuster], would you want a refund?"

## G3 — AI Music Platform Limits & Compensations (Detailed)

### Suno Limits

| Limit | Description | Compensation |
|------|------|---------|
| **Generation duration limit** | Usually 30s-4min | Output multiple short prompts for user to stitch; mark segment-splice point suggestions |
| **Vocals uncontrollable** | Film score usually needs instrumental | Force `instrumental`; if user needs vocals, generate a vocal stem specifically |
| **Limited realism** | AI string fast runs sound too clean | Accept the "fake" and write for it (simplified orchestration, breathing space); or use real sample libraries |
| **Limited mixing space** | Platform doesn't do Dolby Atmos | Output stems for user to do spatial layout in DAW |
| **Harsh loop points** | Long score has clicks | Provide zero-crossing fade / loop tail suggestions |
| **Brand / copyright risk** | Direct input of "John Williams" may be refused | Replace with style description ("in the style of late-Romantic Hollywood leitmotif composer") |
| **Coarse emotional control** | "tension" cannot precisely control intensity | Use specific technique combinations ("polyrhythmic 5/8 + shepard tone + sub drop") |
| **Cannot generate "silence"** | AI tends toward wall-to-wall | Explicitly say "sparse scoring, dramatic silences, ostinato only" in prompt |
| **Multi-instrument layering difficult** | Complex orchestration easily simplified | Split into 3-4 stem prompts, mix in DAW |
| **Cannot precisely hit points** | AI doesn't perceive picture | Mark in prompt "sync point at 0:30, hit on downbeat" |
| **Same prompt multiple generations inconsistent** | Same input different output | Prompt user to generate multiple times and pick the best; provide variant prompts |

### Udio vs Suno Differences

| Dimension | Suno v3.5/v4 | Udio |
|------|---------------|------|
| Max duration | ~4min | ~4min (extendable) |
| Instrumentation precision | Medium | Medium (slightly better) |
| Vocal control | Weak | Slightly stronger |
| Prompt character limit | 200 | More relaxed |
| Commercial license | Pro / Premier tier | More flexible |
| Recommended scenario | Style draft | Refined scoring |

### Compensation Strategies (Comprehensive)

1. **Multiple generations, pick the best**: Suno generates 2-4 variants per generation; pick the closest
2. **DAW secondary mix**: import AI-generated stems into Logic Pro / Cubase / Reaper
3. **Sample-library substitution**: use real sample libraries (Spitfire / BBC SO) to redo key themes
4. **Mix engineer participation**: AI generates "drafts"; final human mix engineer does spatial layout and Hit-Point placement
5. **Segment stitching**: splice multiple 90-second segments into a complete score

## G4 — Output "Anti-Pattern Warning" Self-Check Mechanism

The skill should have a built-in "anti-pattern warning module," self-checking the following 6 items before final output:

1. ✅ **Does it include at least 1 Anti-Reference?** If not, prompt the user to add
2. ✅ **Is there a Silence Spot marked?** Wall-to-Wall must be marked (prevent listening fatigue)
3. ✅ **Does each core character have a motif?** Missing → prompt to complete
4. ✅ **Are the prompt fields complete?** (genre/mood/tempo/instrumental)
5. ✅ **Does it avoid abstract emotion words?** "beautiful", "sad" → concrete techniques
6. ✅ **Does it give mixing / Stems follow-up suggestions?**

### Self-Check Implementation

```python
def validate_score_brief(brief):
    issues = []
    if len(brief.get('anti_references', [])) == 0:
        issues.append("Missing Anti-Reference, suggest adding")
    if not brief.get('silence_spots'):
        issues.append("Silence Spot not marked, may cause listening fatigue")
    for char in brief['characters']:
        if not char.get('motif'):
            issues.append(f"Character {char['name']} missing motif")
    for prompt in brief['suno_prompts']:
        required = ['genre', 'mood', 'tempo_bpm', 'instrumental']
        for field in required:
            if field not in prompt:
                issues.append(f"Prompt {prompt['id']} missing {field}")
    return issues
```

## G5 — Special Handling for Niche Genres

| Genre | Challenge | Counter |
|------|------|------|
| **Silent film** | No dialogue, music carries weight | Wall-to-Wall + anthropomorphic motif + melody-led |
| **VR / 360° video** | Spatial audio + user-controlled time | Object-based spatial audio + Middleware triggers |
| **Interactive drama / game** | User decides rhythm | 16-32 bar Loop + Vertical Layering + Horizontal Branching |
| **30-second ad** | Very short duration + high-density emotion | Single strong motif + Hit Point placement + extreme simplification of orchestration |
| **Documentary** | Real material + restrained score | Source music first + sparse score + character themes + folk instruments |
| **MV (Music Video)** | Existing song, needs adaptation | Remixed stems + spatial reset + Hit Point locked to picture |
| **Podcast Intro** | Short + brand recognition | 5-10 second signature motif + highly recognizable |
| **Experimental short film** | Abstract + boundary-pushing | A24 elevated-thriller paradigm + foley + Infrasound |

## G6 — Common "Signal-Loss" Situations in Communication

| Situation | Counter |
|------|------|
| User script is an AI-generated "run-on" | Prompt user to manually distill key scenes; skill provides "outline reconstruction" mode |
| User only gives dialogue, no scene description | Force-ask each scene's time / location / emotion; provide default paradigm |
| User only says "I want epic feel" | Reverse-ask "Specifically like *Dune* / *Lord of the Rings* / *Avengers* / *Gladiator*?" |
| User uploads PDF / Word that can't be parsed | Prompt to convert to .txt or paste directly |
| User script is extremely short (<5 scenes) | Skip communication, directly generate "expanded score plan," including virtual scenes |
| User gives multiple scripts at once | Process one by one; don't mix |

---

# Appendix G: Score Brief Output Template

## Score Brief Template — Final Output Document Structure

> The final document the skill outputs in Stage 7, in Markdown format. Includes 7 chapters; usable directly as the brief for director-composer communication.

---

# {{Project Name}} Film Score Plan (Score Brief)

> **Generation date**: {{YYYY-MM-DD}}
> **Skill version**: cine-score-composer v1.0
> **Based on**: Director replies + 5-dimension script analysis + score methodology + Suno/Udio prompt templates

## Chapter 1 · Project Meta Info

| Field | Value |
|------|-----|
| **Title** | {{film_title}} |
| **Genre** | {{genre}} (Sci-fi / Thriller / Romance / Epic / Animation / Game / Ad / Documentary) |
| **Duration** | {{duration_min}} minutes |
| **Target platform** | Cinema / streaming (Netflix/Disney+/Apple TV+) / short video / ad |
| **Budget tier** | High (hire orchestra) / Medium (mixed AI + partial live) / Low (pure AI) |
| **Style baseline** | {{one_sentence_style_summary}} |
| **Core type paradigm** | {{type_paradigm}} (A24 elevated thriller / Nolan epic / Star Wars-style leitmotif / psychological thriller / animation / cyberpunk) |

## Chapter 2 · Acoustic Worldview (World Brief)

### 2.1 Physical Texture
| Scene | Texture | Recommended timbre |
|------|------|---------|
| {{SC-01 location}} | {{material}} | {{instruments}} |
| {{SC-02 location}} | {{material}} | {{instruments}} |

### 2.2 Sound-Picture Boundary Strategy
- **Determination**: {{separated / blended / drifting}}
- **Suno prompt impact**: {{strategy}}

### 2.3 Sound Taboo List
| Forbidden instrument | Substitute |
|---------|---------|
| {{forbidden_instrument}} | {{alternative}} |

### 2.4 Anti-Reference Blacklist
- {{film_or_style_director_does_not_want}}
- {{...}}

### 2.5 Temp Track Stance
- **Determination**: {{Temp Love / Temp Hate / No Temp}}
- **Strategy**: {{legal_variant / reverse / skip}}

### 2.6 Score POV (dominant perspective)
- {{Omniscient / Subjective / Environmental}}
- **Ratio** (if mixed): {{ratio}}

## Chapter 3 · Character Theme Library (Leitmotif Bible)

### Character 1: {{character_name}}

**Basic info**
- Character position: {{Protagonist / Villain / Supporting / Object}}
- First appearance: {{scene_id}}
- Core desire: {{desire}}
- Psychological trauma / secret: {{hidden_secret}}

**Leitmotif design**

| Dimension | Setting |
|------|------|
| Interval signature | {{Williams Major Sixth / Octatonic / Same-source variant / ...}} |
| Mode | {{Tonality + Mode}} |
| Lead instrument | {{Solo Cello / French Horn / Celesta / Waterphone / ...}} |
| Texture | {{legato / spiccato / Drone / Ostinato}} |
| Orchestration doubling | {{V1+V2 octave / Cello+Bass / woodwind counterpoint / ...}} |

**Emotion coordinate**: {{Which of the 18 emotion-technique mappings it belongs to}}

**Variation network**
- First appearance: {{scene_id + context}}
- Darkening variation: {{when + how}}
- Resolution variation: {{finale + how}}

### Character 2: {{character_name}}
(Same structure as above)

### Character 3: {{character_name}}
(Same structure as above)

## Chapter 4 · Emotional Arc & Scene-by-Scene Score Sheet

### 4.1 Emotional Intensity Curve (Visualized)

```
Intensity
10 |          ╱╲
 9 |    ╱╲   ╱  ╲         ← {{SC-XX}}: emotional extreme
 8 |   ╱  ╲ ╱    ╲
 7 |  ╱    V      ╲  ╱╲   ← {{SC-XX}}: anti-climax dead silence
 6 | ╱            ╲╱  ╲
 5 |                      ╲ ╱
 4 |                       V
 3 |
 2 |  ← {{SC-XX}}: emotional valley
 1 |
 0 └────────────────────────────→ time
   SC-01 SC-02 ... SC-N
```

### 4.2 Scene-by-Scene Score Sheet

| Scene # | Duration | Dominant emotion | Intensity | POV | Recommended techniques | Lead instrument | Hit Point | Suno Prompt ID |
|------|------|----------|------|-----|----------|----------|-----------|----------------|
| SC-01 | {{X.X min}} | {{emotion}} | {{0-10}} | {{POV}} | {{techniques}} | {{instruments}} | {{timestamp}} | {{prompt_id}} |
| SC-02 | ... | ... | ... | ... | ... | ... | ... | ... |
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

### 4.3 Key-Node Annotations

- **Emotional Peak**: {{SC-XX}} — {{emotion 8-10}}
- **Emotional Valley**: {{SC-XX}} — {{emotion 0-2}}
- **Twists**: {{SC-XX, SC-XX}}
- **Silence Spot marks**: {{SC-XX, SC-XX}} — using contrast to manufacture impact
- **Sub Drop location**: {{SC-XX}} — long sustained tone then sudden fall into silence

## Chapter 5 · Emotional Extremes & "No-Music" Design

### 5.1 Top 5 Emotional Extremes of the Film

#### Extreme 1: {{SC-XX}} — {{event}}
- **Strategy**: {{burst / anti-climax dead silence / crescendo / decrescendo}}
- **Technique combination**: {{3-4 core techniques}}
- **Reference case**: {{Similar handling in same-genre films}}
- **Expected effect**: {{audience psychological expectation}}

#### Extreme 2: ...
(Same structure, total 3-5)

### 5.2 Silence Decisions (Silence Spots)

| Silence Spot | Position | Duration | Score entry point |
|--------------|------|------|------------|
| {{SC-XX}} | {{scene description}} | {{X.X min}} | {{timestamp}} |

### 5.3 Coverage Strategy Overview
- **Wall-to-Wall segments**: {{SC-01 to SC-05}}
- **Sparse segments**: {{SC-06 to SC-08}}
- **Mixed segments**: {{SC-09 to SC-12}}

## Chapter 6 · Suno / Udio Prompt Pack

### 6.1 Full-Cut Core-Theme Prompts

#### Theme 1: Main Theme
```
{{English prompt auto-generated based on suno-prompt-templates.md, 80-200 words}}
```

#### Theme 2: Villain Theme
```
{{prompt}}
```

#### Theme 3: Love Theme (if any)
```
{{prompt}}
```

### 6.2 Per-Scene Prompts

#### SC-01 — {{scene description}}
```
{{prompt}}
```

#### SC-02 — {{scene description}}
```
{{prompt}}
```

(One per scene until SC-N)

### 6.3 Backup Prompts (for multiple-generation, pick-best)

#### Backup 1: Different style variants of the same scene
```
{{prompt A — more Zimmer-leaning}}
{{prompt B — more Williams-leaning}}
{{prompt C — more A24 elevated-thriller-leaning}}
```

### 6.4 Usage Instructions

1. **Suno operation**:
   - Copy prompt → paste into Suno v3.5/v4 input box
   - Select `instrumental` (mandatory)
   - Generate multiple times, pick the best
2. **Udio operation**: same as above; recommended for scenes with high instrumentation-precision requirements
3. **Duration handling**: Suno single max is 4 minutes; long scenes split into multiple segments and stitched
4. **Hit Point sync**: After generation, use Logic Pro / Cubase to adjust timecode to align with picture
5. **Stem separation**: Use Demucs to separate the AI-generated audio's stems; remix in DAW

## Chapter 7 · Delivery & Iteration Guide

### 7.1 Spotting Session Preparation Checklist (When Delivering to Composer)
- [ ] This brief document
- [ ] Complete script + rough-cut timecode
- [ ] Anti-Reference list (avoid wrong direction)
- [ ] Temp Track (if Temp Love, attach original link + BPM)
- [ ] Character-theme motif reference audio (Suno-generated version)
- [ ] Emotional-curve chart
- [ ] Suno prompt pack (used for AI-assisted demo generation)

### 7.2 Temp Track Pitfalls

| Misconception | Consequence | Counter |
|------|------|------|
| Use Temp Track directly as final score | Copyright risk | Must make a "legal variant" (extract rhythm / mood, change melody) |
| Keep Temp too long before starting composition | Hard to overturn later | Make Temp stance clear early in Spotting Session |
| Too close to Temp Track style | Loses originality | Force composer to produce at least 3 differentiated variations |

### 7.3 Stems Split Export Standards (If Composer Provides Final Audio)

Export 6 stems, each as separate WAV/AIFF 24bit 48kHz:
1. **Brass**
2. **Strings**
3. **Synths** (synth / electronic)
4. **Drums** (percussion)
5. **FX Returns** (reverb / delay returns)
6. **Vocal** (if any)

Mirror A/B pairs; allow mixing engineer to adjust independently.

### 7.4 Mixing Suggestions (Driven by AI Platform Limits)

AI platforms don't do Dolby Atmos; spatial layout must be done in DAW:

1. **Balance**: center all the panning first; then adjust levels track-by-track
2. **Compression**: Drum bus through a Limiter for loudness reference
3. **EQ**: High-Pass Filter at 80Hz baseline; avoid low-frequency build-up
4. **Effects**: Send tracks + Return tracks for vocal reverb and delay

Reference tutorial: Logic Pro / Cubase / Reaper mixing four-step method (Balance → Compression → EQ → Effects)

### 7.5 Copyright and Commercial Notes

- Suno commercial license: **Pro/Premier tier** is commercially usable; free tier is personal use only
- Udio commercial license: more flexible; subscription required
- Style description ("in the style of [composer]") may trigger copyright rejection → replace with "in the style of late-Romantic Hollywood leitmotif composer"

### 7.6 Follow-up Iteration Flow

```
[This brief]
    ↓
Composer / AI platform generates Demo
    ↓
Verify against scene score sheet (every Hit Point / emotional intensity)
    ↓
Fine-tune (adjust BPM / orchestration / mode)
    ↓
Final delivery of Stems + Score
    ↓
Mix engineer does Atmos layout + balance
    ↓
Finished cut
```

## Appendix A: Communication Record (Optional Retention)

Record the 3-rounds-of-11-questions director replies for later traceability:

```
Round 1:
Q1 Anti-Reference: {{answer}}
Q2 Temp Track: {{answer}}
Q3 POV: {{answer}}

Round 2:
Q4 Physical texture: {{answer}}
Q5 Sound-picture boundary: {{answer}}
Q6 Sound taboo: {{answer}}
Q7 Emotional extreme: {{answer}}

Round 3:
Q8 Character subconscious: {{answer}}
Q9 Time perception: {{answer}}
Q10 Score coverage: {{answer}}
Q11 Emotional polarity: {{answer}}
```

## Appendix B: References

- 30 YouTube film-scoring tutorial video summaries: `{{path}}`
- Film-scoring knowledge base: `{{path}}`
- Director-communication SOP: `{{path}}`
- Suno prompt templates: `{{path}}`

---

> **This brief is generated by the cine-score-composer skill**
> **Generation time**: {{timestamp}}
> **Validation status**: {{passed G4 self-check 6 items}}

---

# End of Single-File Merged Version

This file contains the **complete content** of the cine-score-composer skill (originally 8 files, 2173 lines), with no omissions.

**Sharing method**: Just copy this .md file; the recipient gets the complete skill.

**Claude Code deployment**: To have Claude Code automatically trigger this skill, place this .md file at `~/.claude/skills/cine-score-composer/SKILL.md` (with the YAML header preserved, Claude will auto-load the description).
