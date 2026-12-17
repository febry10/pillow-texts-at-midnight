# Your Pillow Texts You at Midnight

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/febry10/pillow-texts-at-midnight/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/febry10/pillow-texts-at-midnight/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

One short funny line: the 12 a.m. text from the thing you sleep on.

`main.py` (Python stdlib only, deterministic, no network) writes the line
to `/output/entry.txt`. The text is validated against a mirror of the
sealed gate scorer before it is written: UTF-8 text of 1 to 140
characters, not only white space, ending with a period.

## The line

> You flipped me to the cool side at 11:58. Two minutes later you flipped me back. Make up your mind.

99 characters. Deadpan pillow voice, one concrete detail (the cool-side
flip at 11:58, two minutes before midnight), twist lands on the last beat.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Entry for the [make.fun bounty](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364).
