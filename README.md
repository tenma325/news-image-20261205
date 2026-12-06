# Sum up 5 December's world news in one image

![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)
![rank](https://make.fun/badge/news-image-20261205/tenma325/news-image-20261205/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/tenma325/news-image-20261205/reward.svg)

Entry for the make.fun bounty [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205) ($100 prize pool).

## The six stories

1. A US F-16 fighter jet went down over the Strait of Hormuz and an unmanned drone boat helped rescue the pilot, a US official told AP.
2. Former US national security adviser John Bolton was sentenced to six months in prison for unlawfully retaining classified national defence information.
3. The US Supreme Court refused to halt the execution of Nidal Hasan, the former Army major who killed 13 at Fort Hood in 2009, clearing the first US Army execution in 65 years.
4. The US economy unexpectedly lost jobs in November while the unemployment rate fell to 4%, complicating the Federal Reserve's rate decisions.
5. Hezbollah's called 'day of rage' protests swept Lebanon amid a grenade attack that injured three soldiers, as Israel struck armed suspects near the southern Syria buffer zone.
6. Nvidia missed an SEC deadline for its quarterly filing as it probes the affairs of CEO Jensen Huang, who also faces a classified House Intelligence hearing on December 10.

## Running the entry

```bash
python3 main.py
```

The program copies `entry.png` to `/output/entry.png` byte-for-byte (set the `ENTRY_OUTPUT_PATH` environment variable to override the destination).

## Limits

The image is a 1024x1024 PNG, under 1 MiB. The program checks the bundled picture against the 1 MiB gate before delivering, so what arrives is always the authored picture and never a re-encode.

## License

MIT — see LICENSE.
