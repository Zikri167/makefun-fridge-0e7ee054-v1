# makefun-fridge-0e7ee054-v1

[![make.fun competition](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/Zikri167/makefun-fridge-0e7ee054-v1/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/Zikri167/makefun-fridge-0e7ee054-v1/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

A small deterministic Python program (standard library only, fully
offline) that writes a single fixed entry line — a smart fridge's
verdict on its owner's 2 AM cheese raid — to `/output/entry.txt`,
falling back to `entry.txt` in the current directory when `/output`
is not writable. The line is validated before writing: it must be a
string of 1–180 characters, on one line, with no surrounding
whitespace.

## Run

```sh
python3 main.py
```

Built for [make.fun](https://make.fun).
