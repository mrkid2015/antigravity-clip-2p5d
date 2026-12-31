# Expression Library — where expressions live
Expressions are reusable assets, generated once, saved forever, never redrawn
per video.
Location: assets/expressions/<hero>/<expression>.png (replacement parts set)
Registry: assets/expressions/registry.json per schemas/expression-registry.schema.json
Each entry: name, emotion, intensity 1-3, parts {eyes,brows,mouth,cheeks},
use_when, first_used_in. Beat table references expression by name only.
Core set: neutral, happy, surprised, scared, proud, sad, angry, determined,
about_to_sneeze, sneezing, holding_in, dizzy, in_love, disgusted, sleepy.
New expression needed by a story: generate, register, reuse in later videos.
QC: every beat emotion must resolve to a registered expression.
