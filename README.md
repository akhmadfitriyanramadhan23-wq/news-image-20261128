# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/akhmadfitriyanramadhan23-wq/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/akhmadfitriyanramadhan23-wq/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

**THE WORLD TODAY — Saturday, 28 November 2026.** One newspaper front page
summing up the day's world news in a single 1024×1024 image: 35 stories
first reported on 28 November 2026 — 3 illustrated leads, 10 in-depth
stories, 22 briefs — plus a numbered world map, a by-region count, and a
DATE CHECK box that names the look-alike stories that actually belong to
another day (BepiColombo's Mercury arrival was 21 Nov; Germany's €556bn
budget, the Pacific Archer disabling and the Air Force cloud hack were all
27 Nov).

Lead stories: the blast beside a school in Kunar, Afghanistan (10 killed,
about 110 wounded); Taiwan's local elections, with the KMT holding Taipei
as China sent 33 warplanes around the island; and Russia's record claim of
1,246 Ukrainian drones shot down overnight, with Kyiv offering a Black Sea
ceasefire.

The image is drawn entirely by code — `tools/make-image.py` renders it
procedurally with Pillow (no photographs, no network, no clock, no
randomness; two runs produce byte-identical output). `main.ts` copies the
rendered `entry.png` to the output directory.

## Run it

```sh
python3 tools/make-image.py   # re-render entry.png (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=4g7knchf&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
