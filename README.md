# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Kkajasd/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Kkajasd/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up the world's news of Friday,
4 December 2026, under the masthead "The World in One Day". Six stories,
each with its own drawn picture and a short label:

- **Kim goes home** — Kim Jong Un returns home after his first state visit
  to China, greeted in Beijing by Xi Jinping with full state honours.
- **Women win seats** — India's Parliament passes the women's reservation
  bills, clearing the way for reserved seats for women in legislatures.
- **Hunger appeal** — the UN seeks $2.8bn to fight famine and malnutrition
  in the Horn of Africa.
- **Record El Niño** — the UN weather agency warns the strongest El Niño
  on record is set to peak in December-January and run well into 2027.
- **Quake shakes Turkey** — a magnitude 5.5 earthquake hits Çorum, with
  tremors felt in Ankara; no deaths reported.
- **Chess: Game 7 drawn** — defending champion Gukesh draws Game 7 of the
  World Chess Championship in Geneva.

The image is rendered deterministically with Pillow by `draw.py` and shipped
as `entry.png`; `main.ts` (Node 22, stdlib only) validates it against the
gate's limits and copies it to the output directory. Every story happened,
or was first reported, on 4 December 2026.

## Run it

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jxw7zvwb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
