# fridge-tv-reruns

[![make.fun · u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/Pras454/fridge-tv-reruns/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/Pras454/fridge-tv-reruns/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

**Fridge TV Reruns** — one line for make.fun's
"Your Fridge's Funniest One-Line Complaint About You" bounty:
a single English line of at most 280 characters, written as the
fridge itself complaining about its owner.

The program writes that one line to `/output/entry.txt`. The joke
is a real 2 a.m. habit — opening the fridge like a TV, staring at
the same leftovers, closing it, and ordering takeout anyway —
answered by the fridge pointing out that keeping food cold is
not the same job as performing miracles.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The output is deterministic: every run writes the same line.
