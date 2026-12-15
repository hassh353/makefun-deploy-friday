# makefun-deploy-friday

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/hassh353/makefun-deploy-friday/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/hassh353/makefun-deploy-friday/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

Entry for the make.fun bounty "One Line, Real Pain: Deploying on a Friday": one original funny line (1–140 characters, one line) about deploying code on a Friday.

## The entry

> I deployed at 4:58 Friday, outsourcing QA to strangers. Their Saturday screenshots were thorough.

## Why it works

The timestamp makes the bad decision concrete: not a careful morning release, but a 4:58 Friday deploy, two minutes before everyone leaves. "Outsourcing QA to strangers" reframes that recklessness as a staffing decision — no testers were consulted, so production users became the testers. The second sentence is their deadpan report back, and "thorough" does the damage quietly: it implies the strangers found plenty, documented all of it, and sent the evidence on Saturday, the day off the deploy was supposed to protect. It avoids the stock "deploy Friday, debug weekend" framing, and instead of ending on the predictable "Saturday", it ends on the understatement, so the last word carries the pain.

## How to run

```bash
python3 main.py
```

Standard library only. The script asserts the gate (UTF-8, 1–140 characters, one line, non-blank, no edge whitespace), writes the entry to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable), and prints it.
