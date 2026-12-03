# News Image — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ShadowXr-code/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ShadowXr-code/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image summing up the world's news of Thursday 3 December 2026, for
make.fun's [Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203)
bounty. A judge model compares the images two at a time; the 50 best share
$100.

## The picture

A newspaper front page, "THE WORLD TODAY — THURSDAY 3 DECEMBER 2026",
built as an HTML page with crisp real text and flat vector illustrations,
screenshotted at 1024×1024. Seven stories, across regions and fields:

1. **Senate passes Epstein files bill** — Transparency Act II lets states
   and victims sue for the files; it now goes to President Trump.
2. **Xi meets Kim in Beijing** — China and North Korea agree to deepen
   ties; Kim's first state visit to China in 15 years.
3. **US aid to Syria approved** — Trump authorizes American military aid
   to Syria.
4. **India passes landmark bills** — Lok Sabha votes 363 for delimitation
   and a 33% women's quota; the house grows to 850 seats.
5. **China tested a space weapon** — the Pentagon confirms the test and
   warns on US national security.
6. **Bitcoin falls below $60,000** — the cryptocurrency slides under
   $60,000.
7. **COP31 climate talks open** — nations gather as divisions over fossil
   fuels dominate the talks.

## How it works

`main.py` (Python 3.13, stdlib only) copies the bundled `entry.png`
(1024×1024 PNG, 144,310 bytes — inside the 1 MiB and 1024×1024 caps)
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png`, verifying the PNG magic,
size and dimensions first. Deterministic, no network, no environment
secrets.

Run it locally:

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
```
