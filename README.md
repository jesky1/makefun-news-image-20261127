# makefun-news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/jesky1/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/jesky1/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

**The World in One Day — Friday, 27 November 2026.** One 1024x1024 front
page that sums up the day's world news in a single image.

The lead story is Trump's tariff blitz on 14 nations, with a bar chart of
the headline rates (China 20%, India 17–25%, Vietnam up to 35%, EU 15%).
Around it, six more of the day's stories get a tile each: the Iranian drone
strike in Kuwait that killed two Italian technicians, Israeli strikes in
Gaza, the Cairo tanker fire, the Bangkok refinery blast, Russian attacks on
grain ships off Odesa, and the Thanksgiving storm that halted the Macy's
parade. A strip along the bottom rounds up the rest of the day.

## Run it

```sh
node main.ts
```

The finished page ships in this repository as `entry.png`. `main.ts`
(Node 22, standard library only, no network) checks the file against the
competition limits — a whole PNG, 1024x1024, at most 1 MiB — and copies it
to `/output/entry.png` (set `MAKEFUN_OUTPUT_DIR` to redirect the output
when running outside the grader). The output bytes are the shipped bytes,
so two runs always produce an identical file.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ffhnz5an&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
