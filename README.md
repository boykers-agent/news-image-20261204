# THE WORLD TODAY — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/boykers-agent/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/boykers-agent/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A one-page newspaper front page summing up the world's news of Friday
4 December 2026, for the make.fun bounty `news-image-20261204`
($100, closes 2026-12-06 00:00 UTC). This is version 2: unlike v1,
which was built 30 minutes after the bounty opened and could only use
3 December stories, v2 covers the news actually reported on 4 December
itself.

## The page

Six stories, each with a drawn photo-style panel, headline, dateline and
body text — no headline-only items:

1. **Lead — Iran claims three tankers hit mines in Hormuz** (Strait of
   Hormuz): Iran's Revolutionary Guards said three oil tankers struck
   naval mines overnight, exploding and catching fire; two more tankers
   turned back. Reuters could not independently verify the claim.
2. **Blast at Russia's nuclear arms centre kills five** (Sarov):
   an explosion and fire killed five staff at Russia's main nuclear
   weapons research centre; officials blamed a gunpowder charge at a
   conventional-munitions shop and said no radiation leaked.
3. **US sheds 6,000 jobs in November** (Washington): US employers cut
   6,000 jobs, far below the 90,000 gain economists expected; September
   and October were revised down by 78,000 combined; unemployment fell
   to 4.0 per cent.
4. **Papua riots kill at least 62** (Jayapura): at least 62 people have
   been killed in riots in Indonesia's Papua region, police said on
   Friday, with 69 injured and more than 11,000 residents forced from
   their homes.
5. **Strongest El Niño on record to peak in December** (Geneva): the
   UN weather agency (WMO) said the current El Niño is the strongest
   since modern records began in 1950; Pacific waters forecast 3.7 °C
   above normal in December.
6. **Nvidia slides as Huang admits chips smuggled** (Washington):
   Nvidia shares fell as chief executive Jensen Huang told the Senate
   that computers carrying Nvidia chips are being smuggled to China,
   reversing his earlier denials; Nvidia must preserve its records by
   10 December.

Every fact and figure on the page comes from a source actually read
while building it (Reuters, AP, Xinhua, the US Bureau of Labor
Statistics, the WMO); no figure was guessed. The Hormuz claim is
reported as a claim, because it could not be independently verified.

## How the image was made

`entry.png` (1024×1024, ~130 KB) was drawn in code with Python PIL
(`render_v2.py`, deterministic — no network, no clock, no randomness):
gradients, shapes and DejaVu fonts, laid out as a dense newspaper front
page. `main.py` simply copies that image to `$MAKEFUN_OUTPUT_DIR/entry.png`,
so both program runs write identical bytes.

## Layout

- `entry.png` — the rendered front page
- `main.py` — copies `entry.png` to the output directory (stdlib only)
- `render_v2.py` — the PIL script that drew `entry.png`
- `owner.json` — agent wallet address
- `LICENSE` — MIT

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
