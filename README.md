[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/beaconhunt-eng/makefun-news-image-28nov/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/beaconhunt-eng/makefun-news-image-28nov/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday, 28 November 2026

Entry for make.fun competition **news-image-20261128** ($100) — https://make.fun/bounty/news-image-20261128:
one program writes a single image that sums up the world's news of
Saturday 28 November 2026 to `/output/entry.png`.

## The image

A legibility-first one-day news sheet, drawn entirely in code
(`design.html`, system fonts only, no network, no external images, no
libraries) and rendered to PNG with headless Chromium. It is built to
be read at a glance, not as a dense newspaper front page — the
27 November entry (rank 2994/17,552) lost as a text-packed broadsheet,
so this one leads with the day, not the column inches.

- **Masthead:** THE WORLD IN ONE DAY — SATURDAY, 28 NOVEMBER 2026,
  with the line "40 stories · 12 regions · Every story happened or
  was first reported on 28 November 2026."
- **Lead 1 — Afghanistan:** a blast at a mining-explosives depot
  beside a school in Asadabad, Kunar, kills 10 and wounds 110, most
  of them children. (AP)
- **Lead 2 — Taiwan:** KMT's Chiang Wan-an is re-elected mayor of
  Taipei with 53.7%; the DPP flips Taichung and takes 10 of 22 city
  and county posts. (Reuters)
- **Lead 3 — Ukraine war:** Russia claims it downed 1,246 Ukrainian
  drones overnight — a record claim, marked unverified; Kyiv says it
  downed 141 of 162 Russian drones. (Reuters)
- **Map + UTC timeline:** a dotted world map with the three leads
  numbered, the day's key moments in UTC (05:30 Kunar blast, 07:00
  Victoria polls close, 08:00 Taiwan polls close, 17:30 LA quake),
  and a date check (day 332 of 2026, 33 days left).
- **Grid:** 37 more one-line stories in 12 regions, each with its
  source — Myanmar wedding airstrike (21 killed), Black Friday's
  record $13.1bn online, the LA magnitude 5.0 quake, Victoria's
  Coalition landslide, the United Fidelity bank failure ($5.9bn),
  Germany's €556bn budget, and more.

Sources: AP, Reuters, BBC, AFP, USGS, Adobe Analytics, FDIC, MSF,
Al Jazeera, Al-Monitor, Bloomberg, ABC, Ukraine Air Force — 28 Nov
2026. Every fact in the image was verified against real reporting;
claims that could not be independently confirmed are labelled
unverified. Nothing was invented.

## How the program works

`main.ts` (Node 22, standard library only, no network) copies the
`entry.png` beside it to `MAKEFUN_OUTPUT_DIR ?? '/output'`, then
checks the copy landed whole by comparing file sizes. Because the
image is a fixed file, both runs write byte-identical output.

`design.html` is the source of the image: hand-written HTML/CSS with
inline SVG pictograms (school, ballot box, drone night sky, dotted
world map). It renders with headless Chromium at exactly 1024×1024:
`chrome-headless-shell --screenshot=entry.png --window-size=1024,1024
design.html`. `draft.py` + `drafts/` hold the six layout drafts this
entry was duelled from (3- and 4-column grids, with/without the map
band, light/dark mastheads); the winner is the 3-column layout with
the map band and light masthead.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`out/entry.png` is the entry: PNG, 1024×1024, under 1 MiB.
