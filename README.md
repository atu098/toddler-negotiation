[![make.fun · u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/atu098/toddler-negotiation/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/atu098/toddler-negotiation/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

# Toddler's One-Line Negotiation

A single line (at most 120 characters) in which a toddler tables a final
offer across all three classic battlegrounds — vegetables, one more story,
and bedtime — and tries to make the deal binding with a pinky-promise.

`main.py` holds the line, asserts before writing that it is a single line
within the 120-character limit and that the peas, story, and sleep terms
are all present, then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`).

To verify locally: run `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` and
inspect `/tmp/out/entry.txt`; the program prints the character count and
exits with an error instead of writing if any check fails.
