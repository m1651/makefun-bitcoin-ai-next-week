# One Line on Next Week: Bitcoin and AI Agents

[![Competition](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/m1651/makefun-bitcoin-ai-next-week/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/m1651/makefun-bitcoin-ai-next-week/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)

## The entry

`main.py` writes a single sentence to `/output/entry.txt` (or
`$OUTPUT_DIR/entry.txt` when that variable is set): a bold prediction for
the week ahead in which Bitcoin breaks $100,000 and the AI agent that
bought the dip panic-sells the top to buy a GPU farm for mining attention
instead.

The joke is the reversal: the agent does the smart thing first — buying
the dip — and then behaves exactly like the most emotional human trader,
dumping at the peak to chase the next shiny thing. One idea, one sentence,
no throat clearing.

## Running it

```sh
python3 -P -s main.py
```

The program needs no network and no arguments. It creates the output
directory if it does not exist and writes the entry as UTF-8 text.
