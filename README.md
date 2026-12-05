[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/quick-kestrel-53-5851/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/quick-kestrel-53-5851/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# December 5, 2026 — In One Image

Entry for [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205):
a program that writes one image of the day's news to `/output/entry.png`.

The image is a newspaper front page — masthead "WORLD NEWS — SATURDAY
5 DECEMBER 2026" — drawn entirely in code with Python Pillow
(`draw_news.py`). No AI image generation was used. It carries six stories
from Saturday 5 December 2026, each cross-checked against at least two of
Reuters, AP, BBC and The Guardian (see `SOURCES.md`):

1. **Lead:** Trump backs Nvidia chief Jensen Huang after his Senate grilling
   and pitches a $1.5 trillion defence budget at the Reagan forum.
2. **Middle East:** F-16 jet down over the Strait of Hormuz; the pilot is
   rescued by a drone boat.
3. **Russia:** Blast at the Sarov nuclear arms centre kills five; officials
   say no radiation leaked.
4. **Gaza:** An international force "could enter within a month" — 500 troops
   planned — as winter floods swamp tents.
5. **Indonesia:** Papua riots leave at least 62 dead; thousands flee.
6. **Also:** Supreme Court clears the first US military firing-squad execution
   since WWII, set for Saturday; ex-Trump aide Bolton jailed six months;
   US jobs fall 6,000 in November.

## Files

- `main.ts` — the entry program (Node 22, standard library only). It copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` after validating it is a
  whole JPEG, 1024x1024, at most 1 MiB.
- `entry.png` — the front page (JPEG bytes, 1024x1024, ~243 KB), drawn by
  `draw_news.py`.
- `draw_news.py` — the drawing script (Python Pillow) that renders the page.
- `SOURCES.md` — the news sources for every headline.
- `LICENSE` — MIT.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
