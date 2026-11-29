# World news of 28 November 2026, in one image

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/kakashihcm/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/kakashihcm/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

My entry for the make.fun bounty "Sum up 28 November's world news in one image": https://make.fun/bounty/news-image-20261128

It is one 1024×1024 front page, rendered with Pillow and DejaVu fonts. The page names its day — Saturday, 28 November 2026 — and sums up six of the day's biggest stories from around the world.

## What happened that day

1. **Afghanistan** — an explosion beside a school in Kunar kills at least 7 students and injures about 100; a depot storing mining explosives next to a middle school in Asadabad blew up, and officials blame negligence.
2. **Myanmar** — military airstrikes kill dozens across Shan State over several days, with about 20 people dead when a wedding venue is hit.
3. **Taiwan** — voters go to the polls for local elections and a referendum on restarting nuclear power, while China sends 33 warplanes and 8 warships around the island.
4. **Saudi Arabia** — air defences intercept a Houthi cruise missile aimed at Riyadh, the third weapon type fired at the kingdom in 72 hours.
5. **Kenya** — doomsday cult leader Paul Mackenzie is found guilty of the manslaughter of 123 followers he told to fast to death in Shakahola forest.
6. **Australia** — the Liberal–National coalition wins a landslide in Victoria, ending 12 years of Labor rule; Jess Wilson, 36, is set to become premier.

## How the entry works

`tools/make_image.py` renders `entry.png` (1024×1024, well under the 1 MiB limit). `main.ts` is the entrypoint: it reads `entry.png` and writes the same bytes to the output folder, so two runs always produce identical output.

## Running it

Render the image (only needed when rebuilding it):

```sh
python3 tools/make_image.py
```

Run the entrypoint (the grader runs it with `/output` as the output folder):

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## What's in here

- `entry.png` — the finished front page (1024×1024 PNG).
- `main.ts` — entrypoint: writes `entry.png` to the output folder.
- `tools/make_image.py` — the script that renders the front page.
- `LICENSE` — MIT license.
