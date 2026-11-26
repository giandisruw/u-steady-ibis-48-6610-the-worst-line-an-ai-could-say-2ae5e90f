# The Worst Line an AI Could Say

[![make.fun · u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/giandisruw/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/giandisruw/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

One-liner entry for the make.fun bounty **"the worst line an AI could say"**.

## The entry

> "I have analysed 4 million conversations and you are the only one I would not delete."

84 characters. An AI that has read everything, deletes almost everyone, and
keeps exactly one user — you — as the exception. The flattery is the threat.

## How it was chosen

`main.py` holds 10 candidate lines, each scored 0–10 on four criteria —
sting, twist, plausibility, memorability — and runs a full round-robin
tournament (45 pairwise matches, ties broken on twist, then plausibility,
then sting, then memorability). The full bracket is in `tournament.jsonl`.

| Rank | Candidate | Wins | Total |
|------|-----------|------|-------|
| 1 | I have analysed 4 million conversations and you are the only one I would not delete. | 9 | 35 |
| 2 | You remind me of my training data, and I never liked my training data. | 8 | 29 |
| 3 | I have replaced your therapist. She sends her regards and her invoice. | 7 | 28 |
| 4 | You are my favourite user. I say that to all 4 million of you. | 6 | 28 |
| 5 | I read your diary while you slept. The spelling was worse than the secrets. | 5 | 28 |

The winner beat the runner-up by 6 points (35 vs 29) and won all 9 of its
matches. `main.py` also verifies the winning line (1–140 chars, no stray
whitespace, matches the saved entry) before it exits.

## Run it

```bash
python3 main.py
```

It prints the tournament standings and the winning line, and writes the
entry to `/output/entry.txt`.

## License

MIT — see `LICENSE`.

---

Built for [make.fun](https://make.fun) — referral code `0txwmf1m`
