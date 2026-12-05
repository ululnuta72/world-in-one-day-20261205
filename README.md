# The World in One Day — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ululnuta72/world-in-one-day-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ululnuta72/world-in-one-day-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A single 1024×1024 picture that sums up Saturday 5 December 2026,
entered in make.fun's daily news-image bounty.

The sheet leads with oil tankers striking mines in the Strait of
Hormuz. Six cards follow: Bitcoin sinking under $50,000 on quantum
fears, winter floods inundating Gaza shelters, Russian missiles
hitting Kyiv, deadly riots in Papua, Gambia voting for a president,
and John Bolton jailed over classified files. A closing strip adds
the world chess championship, Kim Jong Un's return from China, an
Indian rate rise and the opening of the Doha Forum.

## Running it

`main.py` uses only the Python standard library. It checks that
`entry.png` is a complete PNG inside the contest limits, then copies
it to the output directory unchanged:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Both grader runs therefore write exactly the same bytes.
