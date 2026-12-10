# Starter Showcase: *The Last Vial* (45s Neo-Noir Sci-Fi Short)

> Generated from a single prompt to `chief-director`, exported with the pipeline's deterministic Python scripts, and verified at **Gate 4 (`Errors=0`)**.

---

## 1. The Input Prompt

```text
Call chief-director: I want to direct a 45-second noir sci-fi short film about a courier carrying a glowing amber glass vial through a rain-swept underground metro station. Let's run G0-G4 cleanly and keep a 15-second Steadicam turnstile chase as our signature one-take.
```

---

## 2. Generated Deliverables (Open & Inspect Directly)

| File | Produced By | What It Proves |
|---|---|---|
| [`script.md`](script.md) → **[`The_Last_Vial_Screenplay.docx`](The_Last_Vial_Screenplay.docx)** | `01-screenplay/scripts/export_screenplay_docx.py` | Industry-standard Hollywood formatting (`Courier New`, cover page, sluglines, parentheticals, page numbers) |
| [`master_plan.json`](master_plan.json) → **[`The_Last_Vial_AI_Production_Master.xlsx`](The_Last_Vial_AI_Production_Master.xlsx)** | `02-pony-cinecut-plan/scripts/generate_master_xlsx.py` | All **8 Sheets / 35 Columns** populated: `4–15s` elastic cuts, protected `E001` cold-open, continuous `@PROP_AMBER_VIAL` transfer to chest holster (`prop_exit`), `16:9 6-Grid` Character Asset Card (`neutral mid-gray` + `soft facial` + `crisp rim light`), `@MAP_METRO_PLATFORM` floorplan + `@ROUTE_S01_COURIER` route map, `BLENDER_EEVEE` lit previs spec for `S03`, pure raw Seedance 2.5 prompts, and composer-free instrumental Suno brief |

---

## 3. Reproduce & Verify Yourself (Zero Errors)

From the repository root:

```bash
python3 en/skills/01-screenplay/scripts/export_screenplay_docx.py \
  --input examples/rain-courier-45s/script.md \
  --output examples/rain-courier-45s/The_Last_Vial_Screenplay.docx --lang en

python3 en/skills/02-pony-cinecut-plan/scripts/generate_master_xlsx.py \
  --input examples/rain-courier-45s/master_plan.json \
  --output examples/rain-courier-45s/The_Last_Vial_AI_Production_Master.xlsx

python3 en/skills/00-cinema-pipeline/scripts/validate_master_xlsx.py \
  examples/rain-courier-45s/The_Last_Vial_AI_Production_Master.xlsx \
  --target-duration 45.0 --stage g4
```

Exact passing output:

```text
[PASS] Stage=g4 | Segments=5 | Total=45.0s | Errors=0
```

---

## 4. Rendered Stills & Final Cut Slot

<!-- REAL_MEDIA_DROP_IN_SLOT:
Drop your rendered character asset card PNG, @MAP_METRO_PLATFORM / @ROUTE_S01_COURIER stills,
Blender EEVEE previs frame, and final cut GIF/MP4 in `examples/rain-courier-45s/media/` and embed them below.
-->

*Ready for rendered media drop-in (`media/`): place your Character Asset Card, Floorplan/Route map, Blender previs clip, or final rendered video here.*
