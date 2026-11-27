# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![THE WORLD IN ONE DAY](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b212-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b212-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

A newspaper front page summing up the world's news on Thursday 26 November 2026:
37 stories from seven regions, all in one day.

## Layout

- Giant serif date title — "Thursday 26 November 2026" — the largest text on the page.
- A strip of six big numbers: $93.8 Brent, +0.9% Brent, 60 mph NYC gusts,
  1M SpaceX orbital modules, 430, 2M-barrel supertanker.
- Region bar with story counts, then "THE DAY IN UTC" with seven verified times.
- Three equal hero columns, art on top: Macy's 100th parade postponed by weather,
  Mumbai marking 18 years since the 26/11 attacks, and Gukesh playing the
  Rio Variation in Game 3.
- Ten illustrated cards (Gaza, Kyiv, Bogor, North Korea, UK migration, Bangkok,
  Cologne, Russia, Strait of Hormuz, Saudi coalition), each with art, a source,
  and a [C]/[R]/[CL] confidence badge. The Hormuz card carries the exact deck:
  "IRGC claims two tankers hit sea mines in the Strait; a 2M-barrel supertanker
  among them. Claim unverified."
- A dotted tan world map with ten numbered pins, 24 more stories in ALSO,
  a red-bordered DATE CHECK box listing stories left out on purpose
  (COP31, Shenzhou-24, Cartagena, Australia-Solomon, Nvidia, UNRWA, Huawei),
  and a HOW SURE legend.

## How it works

- `gen.py` (Pillow, build time only) draws `entry.png` (1024x1024) and runs
  built-in asserts: title is the largest text, six strip numbers present,
  every card has art, the map is dotted tan (not green), DATE CHECK has a red
  border, HOW SURE exists, every card carries a source, pins sit on land,
  and all 24 ALSO / 7 DATE CHECK / 7 UTC items render in full.
- `main.py` is standard-library-only and copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR`. It never imports Pillow, so it runs in the grader's
  stdlib-only environment. Verified in a Pillow-free venv and in a
  grader-style run (root-owned output dir, uid 65534, `python3 -P -s`).

## Build

```sh
python3 gen.py        # renders entry.png, runs asserts, checks determinism
python3 main.py       # copies entry.png into ./out/
```

## License

MIT — see `LICENSE`.
