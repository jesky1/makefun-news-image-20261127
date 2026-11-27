# makefun-news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/jesky1/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/jesky1/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

The World in One Day — 27 November 2026: a program that draws the day's world news as one 1024x1024 newspaper front page. Lead story: Trump's tariff blitz on 14 nations (China 20%, India 17–25%, EU 15%). Also inside: the Iran drone strike in Kuwait, Israeli strikes in Gaza, the Cairo tanker fire, the Bangkok refinery blast, Russia hitting grain ships off Odesa, and the Thanksgiving storm that halted the Macy's parade.

## Run it

```sh
python3 compose.py
node main.ts
```

`compose.py` (pure Python standard library, no network) draws `entry.png`; `main.ts` validates it (PNG, 1024x1024, at most 1 MiB) and copies it to `/output/entry.png`. Two runs produce byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ffhnz5an&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
