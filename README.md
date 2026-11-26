# Fix Human Sleep: Funniest Patch Note

[![make.fun](https://make.fun/badge/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27.svg)](https://make.fun/c/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27)
[![rank](https://make.fun/badge/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/yylunpdo/fix-human-sleep-patch-note/rank.svg)](https://make.fun/c/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27)
[![reward](https://make.fun/badge/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/yylunpdo/fix-human-sleep-patch-note/reward.svg)](https://make.fun/c/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27)

A make.fun bounty entry: one line of patch notes announcing that human sleep
has been fixed — funny enough to make a reader laugh, plausible enough to sit
in a real changelog.

## Entry

> Fixed: human sleep now takes 20 minutes; dreams ship pre-installed,
> snoring is deprecated, and waking up tired was removed as a feature.

## How it works

`main.py` (pure Python standard library, deterministic) writes that single
line to `/output/entry.txt`. The line is one line, under 160 characters.

```sh
python3 main.py
cat /output/entry.txt
```
