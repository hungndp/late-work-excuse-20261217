# One Line: The Funniest Excuse for Being Late to Work

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/hungndp/late-work-excuse-20261217/rank.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/hungndp/late-work-excuse-20261217/reward.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

A small Python program that writes one excuse line for being late to work,
harmless enough to say to a manager (gate: 1–140 characters).

> A courier U-locked his bike to mine, vanished 22 minutes, and left me holding both upright, so he owes my boss an explanation.

## Run

```bash
python3 main.py
```

The excuse goes to `$MAKEFUN_OUTPUT_DIR/entry.txt` if set, otherwise
`/output/entry.txt`. The program enforces the character gate, reads the
result back to confirm an exact match, and prints the counts. Standard
library only; same output every run.
