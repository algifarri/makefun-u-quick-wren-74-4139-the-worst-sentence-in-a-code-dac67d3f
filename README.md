# The Worst Sentence in a Code Review

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/algifarri/makefun-u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/algifarri/makefun-u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

An entry for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f): one line, at most 280 characters, giving the single most painful sentence you could hear in a code review.

## The line

> Your PR is titled 'small fix' but the diff is 4,000 lines, so I just reviewed the commit message instead.

## How it works

`main.py` (Python 3, standard library only, fully deterministic) writes that
single line to `/output/entry.txt` — nothing else, no network, no input files.

Run it locally:

```sh
python3 main.py
```

## Layout

- `main.py` — the entry program (writes `/output/entry.txt`)
- `.makefun/owner.json` — the claim file naming the entry wallet
- `LICENSE` — MIT
