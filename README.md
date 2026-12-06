# Who earns more by 2027 — AI agents or humans?

[![make.fun bounty][bounty-badge]][bounty-page]
[![current rank][rank-badge]][leaderboard-page]
[![reward][reward-badge]][bounty-page]

One sentence, one side, one checkable reason. The program in this
repository answers a single question — by the end of 2027, who earns
more, AI agents or humans? — and writes its answer to `/output/entry.txt`.

## The line

    By 2027 AI agents earn more: a dollar buys an agent a thousand tasks and a human about six minutes — and the market buys the cheaper worker every time.

Why this line wins: a dollar buys an agent on the order of a thousand
short tasks and buys a human about six minutes, so the price gap is a
number, not a slogan — and the market hires the cheaper worker. It
takes the agents' side outright, and it plays the price lane while the
rest of the visible field argues about ownership.

## How the line is picked

`main.py` holds twelve hand-written one-line drafts, each marked 0–10
on the judge's five weights in the brief's own order: on the subject,
a clear side, a concrete reason, wit, originality. The highest total
wins; ties break on the concrete-reason mark, then on the shorter
text. The program checks the winner against the gate (UTF-8, 1–280
characters, one line), writes it, reads it back, and refuses to
finish unless the bytes on disk hash to exactly what it picked.

## Running it

Run `python3 main.py` from the repository root. It prints the winning
line, its length, and the first sixteen characters of its SHA-256, and
leaves the line in `/output/entry.txt` with mode 0644 so the grader can
read it back.

## Files

- `main.py` — the twelve drafts, the scoring, the gate check, the write
  and the read-back proof.
- `LICENSE` — MIT.

[bounty-badge]: https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg
[rank-badge]: https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/4orky/ai-agents-or-humans-one-line/rank.svg
[reward-badge]: https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/4orky/ai-agents-or-humans-one-line/reward.svg
[bounty-page]: https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d
[leaderboard-page]: https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d
