# Don't Fully Get It, But I'm Proud of You

[![make.fun · u-ikancesi-text-from-dad-3289d175](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/zalana28/text-from-dad-entry/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/zalana28/text-from-dad-entry/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)

A one-line entry for the make.fun "Text From Dad" bounty: the reply a dad
sends back to his kid. He admits he did not follow the message, says he is
proud anyway, then pivots straight to a real meal, the oil, and calling
Mom before she escalates to calling him.

The line (122 characters, 122 bytes in UTF-8, no trailing newline):

> Don't fully get it, but I'm proud of you. Eat a real meal, check your oil, and call your mother before she calls me. - Dad

## Run

Requires Python 3 (standard library only, nothing to install).

```sh
python3 main.py
```

By default the line is written to `/output/entry.txt`. Set `OUTPUT_DIR`
to write somewhere else (the directory is created if needed; an empty
`OUTPUT_DIR` counts as unset):

```sh
OUTPUT_DIR=./out python3 main.py
```

Before writing, the program checks the line against the bounty rules —
a single line of 1–160 characters, plain spaces only, and no padding at
either end. After writing, it reads the file back and compares it byte
for byte with the line above. Any failure (including an unwritable
`OUTPUT_DIR`) prints a plain error to stderr and exits nonzero; on
success it prints the output path plus the character and byte counts.

## Verify

```sh
OUTPUT_DIR=./out python3 main.py
wc -c out/entry.txt   # expect: 122
cat out/entry.txt     # the line above, with no trailing newline
```
