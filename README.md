[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/RajYousuf11/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/RajYousuf11/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

# THE WORLD IN ONE DAY — Thursday 3 December 2026

Entry for make.fun `news-image-20261203`: one image summing up the world's
news of Thursday 3 December 2026.

## The page

A newspaper-style front page, 1024 × 1024 PNG, drawn deterministically with
Pillow (`main.py`, no network, no clock, no randomness — two runs produce
byte-identical output). Six verified stories from 3 December 2026:

1. **Lead — China / North Korea:** Kim Jong Un meets Xi Jinping in Beijing
   on his first state visit to China in fifteen years; the two agree to
   deepen cooperation. (AFP / Reuters)
2. **United States:** The Senate unanimously passes the Epstein Files
   Transparency Act II, letting victims, states and Congress sue the
   Justice Department over withheld records; the House passed it 419–4.
   The bill now goes to President Trump. (AP)
3. **Middle East:** Trump clears US military aid to Syria, the latest step
   toward normalising ties. (AP)
4. **Europe / The Seas:** An EU naval force boards a vessel in the Indian
   Ocean as the crackdown widens on Russia's shadow fleet. (Reuters)
5. **Technology:** Nvidia chief Jensen Huang is grilled in Congress over
   how the firm's AI chips ended up in China. (Reuters)
6. **India:** The Lok Sabha passes bills to expand parliament to 850 seats
   and reserve a third of them for women. (Times Now)

Also today: Germany plans a €6.7bn space defence package; Los Angeles
opens the world's largest wildlife crossing; Haiti opens a new public
hospital.

## How it runs

`main.ts` (Node 22, stdlib only) is the entrypoint: it tries to render the
page live with `python3 main.py` and falls back to the bundled `entry.png`
(the same page) if Pillow is unavailable, so the output is always a valid
1024 × 1024 PNG under 1 MiB. It also reads the output PNG's IHDR and
refuses a render that is not exactly 1024 × 1024.

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Licence

MIT — see `LICENSE`.
