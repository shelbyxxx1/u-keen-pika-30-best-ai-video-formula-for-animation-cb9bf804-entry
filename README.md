# u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804-entry

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/shelbyxxx1/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804-entry/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/shelbyxxx1/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804-entry/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A deterministic, standard-library-only Python entry that writes one 993-character
animation formula. The five-step recipe specifies Milo's reference sheet, fixed
seed, three scene prompts, frame handoffs, voice, Foley, music, and export settings.
The program emits the recipe, not a rendered video; no creative tools are needed
to run it.

## Run

Use Python 3.13; no packages or network access are required:

```sh
python3.13 main.py
```

The default destination is `/output/entry.txt`; `/output` must be writable.
To choose a different output directory:

```sh
MAKEFUN_OUTPUT_DIR="$PWD/output" python3.13 main.py
```

Each run clears stale output contents individually, preserves the output directory,
and writes deterministic UTF-8 text. An unset or empty `MAKEFUN_OUTPUT_DIR` selects
`/output`. Do not select a directory containing files you want to keep.

## Initialization

- License: MIT.
- Anchor: `caeb0589f1fce8ab5718f44130c05b384c284d64`.
- Drand quicknet round: `34590605` (receipt in `.makefun/freshness.json`).
