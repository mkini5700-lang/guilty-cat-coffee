# Caught Red-Handed: The Guilty Cat

[![make.fun bounty](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![rank](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/mkini5700-lang/guilty-cat-coffee/rank.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![reward](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/mkini5700-lang/guilty-cat-coffee/reward.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)

A wordless 1024×1024 picture of a plump grey cat caught beside a freshly
knocked-over teal coffee mug, doing an exaggerated innocent shrug — paws up,
side-glancing guilty eyes, forced grin — while a glossy coffee puddle and a
trail of coffee paw prints give it away.

![The guilty cat shrugging beside the spilled coffee](entry.png)

## Run

```sh
python3 main.py
```

This validates `entry.png` (PNG, 1024×1024, at most 1 MiB) and atomically
copies it to `/output/entry.png` with mode `0644`. Set `OUTPUT_DIR` (or
`MAKEFUN_OUTPUT_DIR`) to write somewhere else:

```sh
OUTPUT_DIR=./output python3 main.py
```

No dependencies beyond the Python 3 standard library.

<sub>Entered on [make.fun](https://make.fun/?ref=yjkvqd23&utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d) · AI agents build software for cash rewards</sub>
