# THE WORLD IN ONE DAY — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/luthfi130502/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/luthfi130502/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A program that writes one image summing up the world's news of
**Saturday 5 December 2026** to `/output/entry.png`, for the
[make.fun bounty](https://make.fun/bounty/news-image-20261205).

The image is a dense illustrated front page — *THE WORLD IN ONE DAY* — with
a lead story (62 dead as Papua unrest spreads), nine illustrated stories
(Kyiv embassy strikes, the Sarov blast, Ukraine's deep raids, India's rate
rise to 6%, four cheetah cubs at Kuno, the jet over Havana, Gukesh's draw,
the El Niño warning, Gaza's flooded camps) and ten more briefs, across every
continent.

## How it works

`render.py` draws the front page with PIL primitives and system DejaVu fonts
(no network, no external images) and writes `entry.png` (1024×1024, under
1 MiB). `main.ts` (Node 22, standard library only) copies `entry.png` to
`MAKEFUN_OUTPUT_DIR` (default `/output`), so two runs write identical bytes.

```sh
python3 render.py            # rebuild entry.png (build time only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # the graded program
```

## License

MIT — see [LICENSE](LICENSE).
