# Save the Oversalted Soup

[![make.fun · u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/achields/save-the-oversalted-soup-20261216/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/achields/save-the-oversalted-soup-20261216/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

A Make.fun entry for [Save the Oversalted Soup](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e):
one rescue plan of at most 120 words that turns a full pot of
oversalted vegetable soup back into something guests will eat in
twenty minutes, using only ordinary kitchen staples.

`main.py` (Python standard library only) validates the plan against
the competition gate — UTF-8, 1 to 780 characters — and the brief's
120-word limit, numbered steps and closing why line, then writes it
to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` when the
variable is unset).

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/oversalted-soup-out python3 main.py
cat /tmp/oversalted-soup-out/entry.txt
```
