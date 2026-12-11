[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/tanakatsu33/honest-restart-popup-20261212/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/tanakatsu33/honest-restart-popup-20261212/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

# Restart Required to Update: The Honest One-Line Popup

Entry for the make.fun bounty [Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7).

## What `main.py` does

`main.py` writes a single line of popup text to `entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR` (or `/output` if that variable is unset):

> Restart required. We scheduled this update for 3:12 a.m., watched you open 40 unsaved tabs, and moved it to now. Your work will be restored exactly as it was. The tab you needed will not.

The file is written in binary mode as UTF-8, with no trailing newline. Before it writes anything, the script checks that the text is non-empty, contains no line break of any kind, and is exactly 187 bytes. If any check fails, it exits non-zero and writes nothing.

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

Python 3 only; no dependencies.
