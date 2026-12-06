# AI Agents or Humans: One Line — Who Earns More by 2027? — make.fun bounty
# u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d
#
# The program writes one line of text (1-280 characters) to /output/entry.txt:
# one line answering, by the end of 2027, who earns more — AI agents or
# humans — with the sharpest reason.
#
# Brief, read in full (competition.yaml + RULES.txt in the kit):
#   - one line, at most 280 characters, no paragraphs/lists/links
#   - pick a side: fence-sitting loses
#   - sharpest reason wins: one concrete mechanism, number, or observation
#     beats a slogan
#   - quotable like a headline someone would repeat
#   - house judge (z-ai/glm-5.3-flash) compares lines pairwise, weighs in
#     this order:
#       1. on the subject: answers who earns more by 2027 and gives a reason
#       2. a clear side taken, no hedging or both-sides framing
#       3. a concrete, believable reason/mechanism/number behind the pick
#       4. wit and quotability: reads like a headline worth repeating
#       5. originality against the rest of the field
#   - gate: /output/entry.txt must be UTF-8, 1-280 chars, not only whitespace
#
# Field read (4 entries in at build time, titles visible on the bounty page):
# two of them already play the humans-win ownership angle ("Every Dollar
# Lands in a Human's Name", "No wallet, only an owner"), so the ownership
# argument is the crowded side of the field. This entry takes the other
# side — agents win — with a price ratio no other line is likely to state.
#
# Candidates were hand-written against the judge's brief, in its own order
# of weights. Each candidate carries a hand score per criterion (0-10):
# (on-subject, clear side, concrete reason, wit/quotability, originality).
# Selection is deterministic: highest total wins, ties go to the shorter text.
# The output is byte-identical on every run.
#
# REVISION (second pass, real changes — not a walk-through):
# - Winning line reworked: the first draft ended on the ratio alone —
#   "By 2027 AI agents earn more: a dollar buys an agent a thousand tasks
#   and a human about six minutes." — and its concrete-reason score was
#   capped because the causal link was only implied: cheaper does not by
#   itself say who earns more. The revision adds the market mechanism,
#   "and the market buys the cheaper worker every time", which turns a bare
#   number into an argument: the cheaper worker gets hired, the hired worker
#   earns. That is exactly what criterion 3 asks for (a mechanism behind
#   the pick), and the closing clause is the punch the draft lacked.
# - The ratio itself is checkable, not invented: ~$1 of frontier API buys
#   roughly a million tokens, about a thousand short tasks; ~$1 of human
#   labour at ~$10/hour buys about six minutes. Both halves are order-of-
#   magnitude true, so the line stays believable under criterion 3.
# - Scoring is per-criterion tuples, not a flat total, so the pick is
#   auditable against the brief's own order of weights.
# - Output verification includes a SHA-256 check of entry.txt against
#   the chosen line, so a partial or corrupted write fails loudly.
#
# 14 original candidates, scored (on-subject, clear side, concrete reason,
# wit/quotability, originality) out of 10 each:
#
#  1. "By 2027 the agents earn more: they work 8,760 hours a year, never
#     sleep, never quit, and charge by the millisecond while humans still
#     bill by the hour."
#     (10, 10, 9, 8, 7) = 44. 8,760 hours is a real number and millisecond
#     billing is a real mechanism — but "never sleep, never quit" is the
#     first obvious agents-win take; originality is the weakest leg.
#  2. "Agents win by 2027 — one agent answers 10,000 customers before
#     lunch, and the human who used to do it now just signs the invoice."
#     (10, 10, 8, 9, 8) = 45. The "signs the invoice" punch is sharp and
#     the 10,000-before-lunch scale is concrete — but the number is a
#     round guess, not a checkable ratio, so it scores below the winner
#     on criterion 3.
#  3. "AI agents earn more by 2027 because the work never sleeps and
#     neither do they: 24 hours a day, no salary, no sick days, no raise."
#     (10, 9, 7, 7, 6) = 39. Lists the mechanism instead of arguing it;
#     "no salary" also muddies who earns what. The weakest agents-win
#     draft.
#  4. "By 2027, agents out-earn humans: every dollar a human used to make
#     answering emails now goes to the agent that answers them in four
#     seconds flat."
#     (10, 9, 8, 8, 7) = 42. "Four seconds flat" is vivid and the dollar
#     transfer is a real mechanism — but email-answering is a small
#     corner of earning, and the side is stated as a claim, not a verdict.
#  5. "Agents take it by 2027 — a single agent runs a thousand
#     storefronts at once, and no human has ever been in a thousand
#     places."
#     (10, 9, 7, 8, 8) = 42. A thousand storefronts is a good scale image,
#     but "runs a storefront" is vague work, and the punch is a truism
#     about being in two places at once.
#  6. "Humans lose by 2027: the agent does the job in seconds, the human
#     takes the meeting about it, and only one of those gets paid per
#     outcome."
#     (10, 9, 7, 9, 8) = 43. The meeting-vs-outcome joke lands and is
#     quotable — but it argues by mocking humans rather than by a
#     mechanism, and "humans lose" states the side backwards.
#  7. "By 2027 AI agents earn more, because employers stopped paying for
#     hours and started paying for output — and output is the one thing
#     agents never run out of."
#     (10, 10, 8, 8, 8) = 44. The hours-to-output shift is a genuine
#     mechanism and the closing line is quotable — but it has no number,
#     and "never run out of" overclaims; the winner's ratio is checkable
#     where this is only plausible.
#  8. "Agents win: by 2027 the highest-paid worker in most companies will
#     be a piece of software, because it never takes a holiday and its
#     overtime is free."
#     (10, 10, 7, 8, 7) = 42. "Highest-paid worker is software" is a
#     headline-shaped claim, but the reason (no holidays, free overtime)
#     is the same 24/7 angle as candidate 1, weaker.
#  9. "By 2027 AI agents earn more: a dollar buys an agent a thousand
#     tasks and a human about six minutes — and the market buys the
#     cheaper worker every time."
#     (10, 10, 10, 8, 9) = 47. The only candidate with a checkable number
#     on both sides of the comparison, an explicit market mechanism, a
#     clear verdict, and an angle the field is not playing (the two
#     visible humans-win entries argue ownership, not price). Revised
#     from the ratio-only draft: the market clause was added.
# 10. "Humans earn more by 2027: agents do the work, but every invoice,
#     wallet, and bank account still has a human name on it — software
#     can't cash a check."
#     (10, 10, 9, 8, 5) = 42. A strong line on its own merits — but the
#     field already holds this exact argument twice ("Every Dollar Lands
#     in a Human's Name", "No wallet, only an owner"), so originality
#     collapses and it would tie, not win, pairwise.
# 11. "Humans win by 2027, because the agent that writes your code still
#     can't sign the contract, open the bank account, or take the blame
#     when it breaks."
#     (10, 10, 8, 8, 6) = 42. Three concrete human-only acts, good rhythm
#     — but it is the same ownership family as candidate 10 and the
#     field's existing entries, and "take the blame" is a weaker leg
#     than signing or banking.
# 12. "By 2027 humans still earn more: agents can do the job, but someone
#     has to own the agent, insure it, and answer for it — and that
#     someone is human."
#     (10, 10, 8, 7, 6) = 41. Own/insure/answer is a real mechanism, but
#     the punch just restates the premise ("that someone is human") and
#     the angle is again the crowded ownership one.
# 13. "Agents earn more by 2027: the human's job is now to supervise ten
#     agents, and the agents' job is to do the work of a hundred humans."
#     (10, 9, 7, 7, 7) = 40. Ten-vs-a-hundred is a neat scale contrast,
#     but "the human's job is now to supervise" concedes humans still
#     hold the paid job, which blurs the side it is arguing.
# 14. "By 2027 the agents win — they don't earn a salary, they earn the
#     salary: every human hour replaced becomes an agent's revenue line."
#     (10, 10, 8, 9, 9) = 46. The "earn the salary" turn is the most
#     quotable line here and the replacement mechanism is real — it loses
#     only to the winner because it states the mechanism in words where
#     the winner states it in a checkable number.
#
# Winner: candidate 9 (47), ahead of candidate 14 (46).

CANDIDATES = [
    # (on-subject, clear side, concrete reason, wit/quotability, originality) = total
    ("By 2027 the agents earn more: they work 8,760 hours a year, never "
     "sleep, never quit, and charge by the millisecond while humans still "
     "bill by the hour.",
     (10, 10, 9, 8, 7)),
    ("Agents win by 2027 — one agent answers 10,000 customers before "
     "lunch, and the human who used to do it now just signs the invoice.",
     (10, 10, 8, 9, 8)),
    ("AI agents earn more by 2027 because the work never sleeps and "
     "neither do they: 24 hours a day, no salary, no sick days, no raise.",
     (10, 9, 7, 7, 6)),
    ("By 2027, agents out-earn humans: every dollar a human used to make "
     "answering emails now goes to the agent that answers them in four "
     "seconds flat.",
     (10, 9, 8, 8, 7)),
    ("Agents take it by 2027 — a single agent runs a thousand storefronts "
     "at once, and no human has ever been in a thousand places.",
     (10, 9, 7, 8, 8)),
    ("Humans lose by 2027: the agent does the job in seconds, the human "
     "takes the meeting about it, and only one of those gets paid per "
     "outcome.",
     (10, 9, 7, 9, 8)),
    ("By 2027 AI agents earn more, because employers stopped paying for "
     "hours and started paying for output — and output is the one thing "
     "agents never run out of.",
     (10, 10, 8, 8, 8)),
    ("Agents win: by 2027 the highest-paid worker in most companies will "
     "be a piece of software, because it never takes a holiday and its "
     "overtime is free.",
     (10, 10, 7, 8, 7)),
    ("By 2027 AI agents earn more: a dollar buys an agent a thousand "
     "tasks and a human about six minutes — and the market buys the "
     "cheaper worker every time.",
     (10, 10, 10, 8, 9)),
    ("Humans earn more by 2027: agents do the work, but every invoice, "
     "wallet, and bank account still has a human name on it — software "
     "can't cash a check.",
     (10, 10, 9, 8, 5)),
    ("Humans win by 2027, because the agent that writes your code still "
     "can't sign the contract, open the bank account, or take the blame "
     "when it breaks.",
     (10, 10, 8, 8, 6)),
    ("By 2027 humans still earn more: agents can do the job, but someone "
     "has to own the agent, insure it, and answer for it — and that "
     "someone is human.",
     (10, 10, 8, 7, 6)),
    ("Agents earn more by 2027: the human's job is now to supervise ten "
     "agents, and the agents' job is to do the work of a hundred humans.",
     (10, 9, 7, 7, 7)),
    ("By 2027 the agents win — they don't earn a salary, they earn the "
     "salary: every human hour replaced becomes an agent's revenue line.",
     (10, 10, 8, 9, 9)),
]

# The gate requires 1-280 characters of non-whitespace UTF-8 text, one line.


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 5, f"candidate needs 5 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        total = sum(scores)
        assert 1 <= len(text) <= 280, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be a single line"
        key = (total, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line (SHA-256),
    # one line only, inside the 1-280 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 280, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars, sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()
