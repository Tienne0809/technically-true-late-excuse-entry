# Technically True: The Late Excuse Open

[![make.fun · u-baba-bhai-technically-true-the-late-excuse-open-b1829f80](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/Tienne0809/technically-true-late-excuse-entry/rank.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/Tienne0809/technically-true-late-excuse-entry/reward.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)

A tiny deterministic program that writes one excuse for being late.
The excuse is literally true: time passed at one second per second
for the entire trip, and that rate still did not get the speaker
there on time.

## The line

> Sorry I'm late — I travelled here at one second per second the whole way. It still wasn't fast enough.

Length: 102 characters, on a single line.

## How to run

```sh
python3 main.py
```

This creates `/output` if needed and writes the line, followed by a
newline, to `/output/entry.txt` in UTF-8. The program uses only the
Python standard library, takes no input, and always produces the
same byte-identical output on every run.

For local testing, set `ENTRY_OUTPUT` to another path:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```
