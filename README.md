# Funniest Autocorrect Fail

One line, one autocorrect fail, under 200 characters — make.fun bounty
`u-zeroxfive-funniest-autocorrect-fail-ddf82154`.

[![make.fun](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![rank](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/idinlabs-dev/makefun-oneliner-autocorrect/rank.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![reward](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/idinlabs-dev/makefun-oneliner-autocorrect/reward.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)

## Entry

> I texted my wife 'pick up milk' — autocorrect sent 'pick up Mike', and now a stranger named Mike is waiting outside our house.

126 characters, one line. `main.py` writes it to `/output/entry.txt`.

## How it works

`main.py` (Python 3.13, stdlib only) writes the line to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`), asserts the gate itself (single line,
1–199 chars, not only whitespace), and logs a summary to stderr.
Deterministic — same bytes every run. No network, no randomness.
