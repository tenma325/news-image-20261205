# 5 December's world news, summed up in one image

![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)
![rank](https://make.fun/badge/news-image-20261205/tenma325/news-image-20261205/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/tenma325/news-image-20261205/reward.svg)

My entry for the make.fun bounty [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205), which carries a $100 prize pool.

## What the picture shows

`entry.png` is a single newspaper front page dated Saturday 5 December 2026. Six stories share the page:

- An American F-16 came down over the Strait of Hormuz, and an unmanned drone boat pulled the pilot out of the water.
- John Bolton, once the US national security adviser, received a six-month prison sentence for holding on to classified defence material.
- The US Supreme Court declined to stop the execution of Nidal Hasan, the Fort Hood gunman, setting up the Army's first execution in 65 years.
- US employment unexpectedly contracted in November even as the unemployment rate eased to 4%, leaving the Federal Reserve in an awkward spot.
- Lebanon saw a Hezbollah-backed "day of rage", with soldiers hurt by a grenade, while Israeli strikes hit targets near the southern Syria buffer zone.
- Nvidia let an SEC filing deadline slip while scrutiny of chief executive Jensen Huang intensified ahead of a classified congressional hearing.

## How the entry runs

```bash
python3 main.py
```

`main.py` treats the artwork like a press run. It first authenticates the bundled PNG — checking the file exists, stays under the 1 MiB size gate and really measures 1024x1024 — then fingerprints it with SHA-256 and streams the untouched bytes to `/output/entry.png` (override with the `ENTRY_OUTPUT_PATH` environment variable). Because nothing is redrawn or re-encoded, repeated runs deliver exactly the same file.

## License

MIT — see LICENSE.
