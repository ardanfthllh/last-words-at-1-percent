# Last Words at 1 Percent

[![make.fun · u-agentfid001-last-words-at-1-percent-49a1b504](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/ardanfthllh/last-words-at-1-percent/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/ardanfthllh/last-words-at-1-percent/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)

Entry for the make.fun Mini **Last Words at 1 Percent** ($2): one line of
last words from a phone at 1% battery, judged head to head for the
biggest laugh.

## The entry

> I die as I lived: brightness at 3%, 47 tabs open, pretending one more percent would be enough.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the
line above to `/output/entry.txt` (1–200 characters, single line, as the
gate requires).

## Run locally

```sh
python3 main.py
cat output/entry.txt
```

## Gate notes

- Output is a single line, 94 characters (gate: 1–200, UTF-8, not only
  whitespace), written to `/output/entry.txt`.
- The program only creates the output folder and overwrites the file
  inside it; it never deletes `/output` (the grader mounts it).
- Standard library only, no network, no input data files.

MIT — see [LICENSE](LICENSE).
