# Make 2.5D Story Clip

Build narration-driven 2.5D animated story clips: 2D cut-out puppet characters
with bone rigs inside low-poly 3D environments, graphic inserts for numbers,
voice-first timing. AI decides content, Python orchestrates and verifies,
C++ renders deterministically. One master timeline; voice timing is the axis.

Full measured breakdown: `references/breakdown-full.md`.
Director rulebook: `references/rulebook-director.txt`.
Directing-only work (locked dialogue, prompts): use `direct_2p5d_animated_clips`.

## Pipeline gates, in order

1. Script lock: single premise, hook = premise + first scene + immediate problem,
   causal chain, open loops, setup-payoff, measurable escalation, callback ending.
   Output `script.md` + `beat-table.json` valid against `schemas/beat-table.schema.json`.
2. Voice lock: generate per semantic beat chunk with emotion label; extract cue
   points from waveform with `python/timing_chart.py` into `timeline.json`.
3. Visual direction: fill subject, visual verb, shot size, camera movement,
   easing, hit point, hold, reaction, insert for every beat. Locked dialogue
   stays verbatim; only visuals change.
4. Asset lock: model sheet, replacement facial parts, hand-pose library,
   modular skins, environment, graphic templates, per consistency bible.
   Verify with `python/asset_check.py` before animating.
5. Animatic: render rough timing first; approve rhythm before detail.
6. Animation + physics: C++ engine in `cpp/` renders deterministic frame
   sequence (fixed timestep, fixed seed, offline capture).
7. Audio mix: `python/audio_mix.py` ducks music under voice, places foley/SFX
   on hit points, loudness-normalizes to -14..-16 LUFS, true peak under -0.5 dBTP.
8. QC: `python/qc_report.py`; muted test understands the thread, audio-only
   test understands the information, one viewing retells rule + final consequence.

Never detail a later gate to hide a fault in an earlier one.

## Non-negotiable directing rules

- Beat 1.7-2.5s, one new piece of information per beat, chunk 3-5 beats.
- Keyword -> subject -> visual verb -> shot size -> camera movement -> hit point
  -> hold 0.3-0.8s -> reaction. Gesture stroke lands on the stressed keyword.
- Shot size by information type; one camera movement per shot with easing;
  hit point at the end of the easing curve. No aimless pan, no naked zoom.
- Hard cuts on narration beats; 180-degree rule; screen direction consistent;
  no repeated shot/background; no static unremarkable frame over 3s.
- Rig hierarchy root/hips -> spine -> chest -> neck -> head; joint limits;
  idle loop on every character; crowd phase offset; foot sliding zero;
  contact shadow grounds every character; lighting matches environment.
- Numbers and rules always get a graphic insert readable in one second,
  never covering the face during an emotional beat.
- Sound layers: ambience, music bed (quirky pizzicato/marimba underscore,
  slow cue under narration, faster cue at payoff), foley on contact frames,
  SFX on hit points, voice clearest. Deliberate silence before reveal.

## Roles

- AI: script, beat table, visual direction, asset generation, emotional voice
  chunks, semantic QC. Prompts in `prompts/`.
- Python: orchestration, timing chart, asset verification, audio mix, QC metrics.
  Scripts in `python/`, run with `python3`, only stdlib + ffmpeg required.
- C++: skeletal runtime, 2.5D renderer, camera rig, physics handover,
  deterministic frame capture. Skeleton in `cpp/` (CMake, raylib-ready).

## Project layout

```
projects/<clip-name>/
  script.md  beat-table.json  timeline.json
  voice/     # chunks by beat code
  frames/    # rendered sequence
  final.mp4
```

## Build order for a new setup

1. Schemas + beat table + timing chart.
2. Minimal C++ renderer: one rigged character, one environment, one camera move.
3. 60-second test clip, 25-35 beats, hook to payoff.
4. Audio mix + automated QC.
5. Only then expand asset library, skins, crowd, graphic templates.

## Style, expressions, errors, growth

- Style bible first (`references/style-bible.md`): 12 reference screenshots,
  own hero never copied, lock palette/lighting/camera/typography/sound/thumbnail.
  Hero + home set built once, reused every video.
- Expressions are registered assets (`references/expression-library.md`,
  `assets/expressions/registry.json`): generate once, name in beat table,
  reuse forever. `python/check_expressions.py` blocks unregistered emotions.
- Error catalog (`references/error-catalog.md`): floating, sinking, clipping,
  wrong bend, foot sliding, scale lie, prop teleport, effect into empty air,
  effect covering face, missing effect on repeat, gesture/expression mismatch,
  dead idle, flat light, camera too far. Self-check stills and fix before
  showing the user. `python/check_scene_physics.py` catches spatial faults
  from scene-state JSON (`schemas/scene-state.schema.json`).
- Proxy workflow (`references/proxy-render-workflow.md`): toolchain test,
  shot list, contact sheet, self-check, proxy render, approval gates
  (script yes, six full-quality stills yes), only then full render.
- Idea validation (`references/idea-validation.md`): proven-twice rule across
  two channels, keep type change details, start with 15s test.
- Dubbing (`references/dubbing-localization.md`): own dubs, same voice identity,
  localized title/description/thumbnail per language; growth multiplier.

## Tool guide and error learning

- How to call every tool and read its output: `references/tool-guide.md`.
- Error learning (`references/error-learning.md`): when the user reports an
  error and it is fixed, record it permanently with `python/learn_error.py`
  into `assets/error-registry.json` (error, prevention rule, check method).
  Machine-checkable rules go into a validator; visual rules go into the
  error catalog and self-check prompt. Before directing or delivering any
  similar clip, read the registry and run `python/check_error_registry.py`.
  A learned rule is never removed unless the user explicitly removes it.
  Delivery report states how many learned rules were checked.
