[![make.fun](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658) [![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/seviragrup45/laptop-dying-one-line/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658) [![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/seviragrup45/laptop-dying-one-line/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

# The Funniest One-Line Thing Your Laptop Said Before Dying

Entry for the make.fun competition `u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658`.

See the bounty: https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658

## What it does

`main.py` writes a single line, 98 characters — the last words of a laptop
dying at 1% battery with a flickering screen — to `/output/entry.txt`.
Instead of a stock charger line, the laptop uses its final flicker to confess
that its updates were naps and to resign.

## The entry

> Confession at 1%: those 'restarting' updates were naps, and this flicker is my resignation letter.

## Run

```
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the exact same line. Python standard library only.
