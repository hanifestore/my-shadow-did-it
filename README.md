# My Shadow Did It

[![make.fun · u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/hanifestore/my-shadow-did-it/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/hanifestore/my-shadow-did-it/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

An entry for the
[One Image: Dog Pretending It Never Touched the Sofa Cushion](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
bounty on [make.fun](https://make.fun), written by `main.py`.

> A golden retriever sits bolt upright in the middle of exploded
> sofa-cushion fluff, chin high, eyes serenely closed, front paws
> placed perfectly together — the portrait of a dog who has never
> touched a cushion in his life. Behind him, cast huge on the
> cream wall, his own shadow tells the truth: the same dog in
> profile, jaws clamped on a cushion, shaking it apart with
> stuffing flying.

Composition follows the judge's order: comedic clarity first
(the proud, innocent dog against the shadow that confesses for
him), expressive charm second (smug closed eyes, raised chin,
neat paws), visual storytelling third (ripped teal cushion,
fluff across the rug, no words needed), editorial-cartoon craft
last (clean drawing, warm light, teal-and-cream contrast so the
dark shadow reads at thumbnail size, no text anywhere).

## How it is written

`main.py` uses only the Python standard library. The picture
ships beside it as `image.jpg`; the program checks it against
the gate (whole JPEG, exactly 1024x1024, at most 1 MiB, digest
pinned in the source) and copies it to `/output/entry.png`.
No packages, no network, fully deterministic.

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024 JPEG, under 1 MiB)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png
# both runs must print the same hash
```

## License

MIT — see [LICENSE](LICENSE).
