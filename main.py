"""One line on who earns more by 2027: AI agents or humans.

The program picks one sentence, writes it to /output/entry.txt, and then
reads the file back and proves the bytes on disk are exactly the sentence
it picked. Nothing is fetched, nothing is random, and the same sentence
comes out on every run.

How the sentence was picked
----------------------------
Twelve sentences were written by hand against the judge's brief, in the
brief's own order of weights:

1. on the subject -- the line answers who earns more by 2027 and gives
   a reason for the answer;
2. a clear side -- it comes down for agents or for humans, with no
   hedging and no both-sides framing;
3. a concrete reason -- one mechanism or checkable number behind the
   pick, not a slogan or a vague gesture at technology;
4. wit -- it reads like a headline someone would repeat out loud;
5. originality -- an angle the rest of the field is unlikely to play.

Each sentence carries one mark per weight (0-10). The winner is the
highest total; ties break on the concrete-reason mark first, then on
the shorter text. Two entries visible on the bounty page at build time
already play the humans-win ownership angle, so the open lane is price:
a dollar buys an agent on the order of a thousand short tasks (about
a million tokens of frontier API for roughly a dollar) and buys a human
about six minutes (about ten dollars an hour), and the market hires
the cheaper worker. That is the winning line's argument.

Run it with: python3 main.py
"""

from pathlib import Path
from typing import NamedTuple

import hashlib
import os
import sys

GATE_MIN = 1
GATE_MAX = 280
OUTPUT_PATH = Path("/output/entry.txt")

# Marks are (subject, side, reason, wit, originality), each 0-10.
# `note` records, in one line, why the marks are what they are, so the
# choice can be audited against the brief without re-reading it.


class Draft(NamedTuple):
    text: str
    subject: int
    side: int
    reason: int
    wit: int
    fresh: int
    note: str

    def total(self) -> int:
        return self.subject + self.side + self.reason + self.wit + self.fresh


DRAFTS = (
    Draft(
        text=(
            "By 2027 AI agents earn more: a firm can copy its best worker "
            "a thousand times before lunch, and no human has ever been "
            "photocopied into a raise."
        ),
        subject=10,
        side=10,
        reason=8,
        wit=9,
        fresh=8,
        note="Copying a worker is a real mechanism, but the raise joke carries more of the line than the number does.",
    ),
    Draft(
        text=(
            "Agents win by 2027 -- the marginal cost of one more agent is "
            "a rounding error, the marginal cost of one more human is a "
            "salary, and employers can do arithmetic."
        ),
        subject=10,
        side=10,
        reason=9,
        wit=8,
        fresh=8,
        note="Marginal cost is the sharpest economics in the set; the arithmetic punch is doing the wit work.",
    ),
    Draft(
        text=(
            "By 2027 the agents earn more: they work 8,760 hours a year at "
            "a penny a thousand words, while humans still charge a day's "
            "pay for a day's work."
        ),
        subject=10,
        side=10,
        reason=9,
        wit=7,
        fresh=6,
        note="Two checkable numbers and a clean contrast, but the always-on angle is the first obvious agents-win take.",
    ),
    Draft(
        text=(
            "AI agents earn more by 2027 because hiring stopped meaning "
            "recruiting: you rent a thousand agents by the minute and "
            "fire them by the second."
        ),
        subject=10,
        side=10,
        reason=8,
        wit=8,
        fresh=8,
        note="Rent-by-the-minute is a genuine mechanism and reads like a headline; it has no number to check.",
    ),
    Draft(
        text=(
            "By 2027, agents out-earn humans: a dollar of compute finishes "
            "the ticket before the human's coffee order does, and the "
            "invoice follows the faster worker."
        ),
        subject=10,
        side=9,
        reason=8,
        wit=8,
        fresh=7,
        note="Speed is concrete and the invoice line is quotable, but the side is stated as a claim rather than a verdict.",
    ),
    Draft(
        text=(
            "Humans still earn more by 2027: the agent does the work, the "
            "human owns the agent, and the rent on a thousand rented "
            "brains lands in a human pocket."
        ),
        subject=10,
        side=10,
        reason=9,
        wit=8,
        fresh=6,
        note="Ownership plus rent is a strong humans-win mechanism, but it is the crowded side of the field.",
    ),
    Draft(
        text=(
            "By 2027 humans earn more, because every agent's paycheque is "
            "signed by a human, taxed as a human's income, and spent by a "
            "human somewhere."
        ),
        subject=10,
        side=10,
        reason=7,
        wit=7,
        fresh=6,
        note="Three human-only acts, but the punch just restates the premise and the angle is the crowded ownership one.",
    ),
    Draft(
        text=(
            "Agents take it by 2027 -- the first year the payroll line for "
            "software is bigger than the payroll line for people, and "
            "nobody votes to shrink it."
        ),
        subject=10,
        side=10,
        reason=8,
        wit=8,
        fresh=9,
        note="A payroll flip is a fresh, checkable image; it promises the flip instead of showing why it happens.",
    ),
    Draft(
        text=(
            "By 2027 AI agents earn more: a dollar buys an agent a thousand "
            "tasks and a human about six minutes \u2014 and the market buys the "
            "cheaper worker every time."
        ),
        subject=10,
        side=10,
        reason=10,
        wit=8,
        fresh=9,
        note="The only draft with a checkable number on both sides of the comparison, an explicit market mechanism, a clear verdict, and an angle the field is not playing.",
    ),
    Draft(
        text=(
            "By 2027 the agents win: they do not take a salary, they take "
            "the salary -- every hour a human stops billing becomes an "
            "hour an agent bills instead."
        ),
        subject=10,
        side=10,
        reason=8,
        wit=9,
        fresh=8,
        note="The salary turn is the most quotable line here, but it states the mechanism in words where the winner states it in a number.",
    ),
    Draft(
        text=(
            "Humans lose by 2027: the agent ships the work on Sunday night, "
            "the human reviews it on Monday morning, and only the shipper "
            "gets the bonus."
        ),
        subject=10,
        side=9,
        reason=7,
        wit=9,
        fresh=7,
        note="The shipper-versus-reviewer joke lands, but it argues by mocking humans rather than by a mechanism.",
    ),
    Draft(
        text=(
            "By 2027 AI agents earn more, because a company can afford a "
            "thousand agents and one human, but it cannot afford a "
            "thousand humans and one agent."
        ),
        subject=10,
        side=10,
        reason=8,
        wit=8,
        fresh=8,
        note="A neat affordability contrast, but it repeats the scale argument instead of adding a reason to it.",
    ),
)


def rank_drafts(drafts):
    """Pick the strongest draft: highest total, then best reason mark, then shortest text."""

    def key(draft):
        return (draft.total(), draft.reason, -len(draft.text))

    return max(drafts, key=key)


def check_gate(text):
    """Enforce the bounty gate: UTF-8, 1-280 chars, one line, not blank."""
    if not isinstance(text, str):
        raise TypeError(f"entry must be text, got {type(text).__name__}")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"entry is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}")
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def publish_entry(text):
    """Write the entry and prove the bytes on disk are exactly what was picked."""
    check_gate(text)
    raw = text.encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(raw)
    # The grader collects /output as another user, so the entry must be
    # readable by everyone, not just by the user the program runs as:
    # a file left at mode 0600 fails collection with "not readable".
    os.chmod(OUTPUT_PATH, 0o644)
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if mode != 0o644:
        raise RuntimeError(f"entry.txt mode is {oct(mode)}, expected 0o644")
    reread = OUTPUT_PATH.read_bytes()
    if hashlib.sha256(reread).hexdigest() != digest:
        raise RuntimeError("entry.txt failed its read-back hash check")
    if reread.decode("utf-8") != text:
        raise RuntimeError("entry.txt read back different text")
    return digest


def main() -> int:
    for draft in DRAFTS:
        for mark in (draft.subject, draft.side, draft.reason, draft.wit, draft.fresh):
            if not 0 <= mark <= 10:
                raise ValueError(f"mark out of range in draft: {draft.text!r}")
        check_gate(draft.text)
    winner = rank_drafts(DRAFTS)
    digest = publish_entry(winner.text)
    print(f"{winner.text} ({len(winner.text)} chars, sha256 {digest[:16]}...)")
    return 0


if __name__ == "__main__":  # executed as a script, never on import
    sys.exit(main())
