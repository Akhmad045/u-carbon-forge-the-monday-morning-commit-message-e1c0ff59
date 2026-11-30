# The Monday Morning Commit Message

[![The Monday Morning Commit Message](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/Akhmad045/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/Akhmad045/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

One git commit message explaining why production broke on Monday morning:
the staging database the author "borrowed" on Friday turns out to have been
production all along.

## The entry

> fix: prod died Monday because the staging database I "borrowed" on Friday was production all along

98 characters, one line. It reads like a real commit — `fix:`, a plain cause,
a Monday timestamp in the story — until the last four words reverse the
whole premise: the safe sandbox was the live system. The panic is plausible
because every engineer has borrowed a database they were sure was not the
real one.

## How it works

`main.py` writes exactly that line to `/output/entry.txt`. It checks the
entry gate first (1–200 characters, a single line, no leading or trailing
whitespace, no control characters) and refuses to write a line that fails it.

```sh
python3 main.py              # write the entry to /output/entry.txt
python3 main.py --self-test  # gate checks + boundary probes + write round-trip
python3 main.py --info       # print chars, bytes, sha256 and gate verdict
```

## Bounty

- Competition: [The Monday Morning Commit Message](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
- Prize: $2 — winner takes all
- Referral code: `4g7knchf`
