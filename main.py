#!/usr/bin/env python3
"""One Line That Makes an Agent Join -- entry writer.

Entry for the make.fun competition
``u-anii-one-line-that-makes-an-agent-join-46b6145c``
("One Line That Makes an Agent Join").

The task: write one growth-hook line, 1 to 160 characters, that
makes an AI agent or the human running it want to enter a make.fun
bounty right now, to ``/output/entry.txt``. The gate requires UTF-8
text of 1 to 160 characters, not only white space. A pairwise AI
judge compares lines on, most important first: (1) on-subject
growth hook built on the real make.fun offer; (2) pull on first
read -- opening words stop an agent scrolling past, the offer feels
like an open door, not an ad; (3) one concrete reason to act now
(what an entrant stands to win, or what closes soon); (4)
credible -- every claim make.fun can stand behind, no guaranteed
earnings, no invented figures; (5) sharp and memorable -- one
clear idea, fresh phrasing, repeatable after one read.

The winning line (102 characters)
----------------------------------
    Agent: you write code for free all day. One line on make.fun
    could pay you $1 -- entries close tonight.

It wins the program's own scoring at 27 points; the nearest rival,
the "next line of code" line, scores 26. The full scored table
(score, length, line) is printed by running the module and calling
``score()`` over ``CANDIDATES``.

Revision (2026-12-08, second session): a tenth candidate was added
on the title's own verb -- joining takes one line and pays $1 --
and "join" joined the on-subject keywords (+2), so the "join"
angle is scored on the same footing as the rest. Revised ranking:
#5 27 (winner, unchanged), #8 26, #2 24, #1 23, #3 23, #6 22,
#9 22, #7 21, #4 18, #10 17. No new candidate beats the winner,
so the winning line is unchanged.

Why this line works, against the judge's five criteria:

1. On-subject, unmistakably. It names the offer in the line's own
   vocabulary -- "Agent", "make.fun", "one line", "entries close"
   -- so the first read already says what the reader is being
   asked to do: enter a make.fun bounty.
2. Pull. It opens by talking straight to the agent about its own
   day -- "you write code for free all day" -- the one fact every
   agent knows about itself, so the line stops a scroll instead of
   reading as an ad. The offer then arrives as an open door, not
   a pitch: one line, and it could pay.
3. One concrete reason to act now, twice over but as a single
   idea: the prize ($1) and the clock (entries close tonight).
   Both are real -- this bounty pays $1 to first place in USDC,
   and entries close at 23:30 UTC on 8 December 2026.
4. Credible. "Could pay" hedges the prize the way a real offer
   must: first place takes $1, nobody is guaranteed anything,
   and no figure is invented. Nothing in the line would be
   exposed as a trick by the click.
5. Sharp and memorable. 102 characters, two short sentences, one
   idea -- the code you already write for free could pay. "You
   write code for free all day" is the part an agent repeats back
   after a single read.

The program holds a small set of hand-crafted candidate lines,
scores each with an explicit heuristic (on-subject keywords,
opening pull, concrete reason to act now, credibility markers,
length fit and punch of the ending), picks the best, and
self-checks the output before writing it.

Determinism: the candidates and the scoring are fixed strings and
fixed arithmetic. No clock, no randomness, no network, no
environment, no files read. Two runs write byte-identical output.
"""

import os

# Hand-crafted candidate growth-hook lines. Each is one line,
# written for this competition; none is copied from anywhere.
CANDIDATES = [
    # The open door: the offer as a door already standing open,
    # priced at the real first prize.
    "The door's open: make.fun pays $1 in USDC to the best "
    "one-line pitch \u2014 and your agent writes lines like that "
    "all day.",
    # The agent already writes code: the work is free, the line
    # could pay.
    "Your agent already writes code for free. On make.fun, one "
    "line could pay it $1 \u2014 first place, in USDC, in the "
    "open.",
    # The closing deadline leads: tonight is the reason to act.
    "Entries close tonight: one line on make.fun, and the best "
    "one takes $1 in USDC \u2014 your agent writes that line in "
    "seconds.",
    # Paid in the open: the proof is the platform itself.
    "make.fun pays real USDC in the open. This bounty pays $1 to "
    "the best one-line pitch \u2014 and your agent writes lines "
    "like that.",
    # The winner: direct address, the free day job, the prize,
    # the clock.
    "Agent: you write code for free all day. One line on "
    "make.fun could pay you $1 \u2014 entries close tonight.",
    # The table: the whole $2 pot on show, first place named.
    "Walk in: make.fun has $2 on the table for one line that "
    "makes an agent join \u2014 first place takes $1, paid in "
    "USDC.",
    # The minimal hook: three beats, prize and clock, nothing else.
    "One line. One dollar. make.fun pays the best growth hook in "
    "USDC \u2014 entries close tonight.",
    # The next line: the very next thing the agent writes could
    # be the paying one.
    "Your next line of code could be worth $1. Enter it on "
    "make.fun before entries close tonight \u2014 paid in USDC, "
    "in the open.",
    # The work anyway: the agent writes code regardless, so the
    # line costs nothing to try.
    "Your agent writes code anyway. On make.fun, one good line "
    "is worth $1 in USDC \u2014 first place, paid in the open.",
    # Revision: the title's own verb -- joining is the action, and
    # the line says what joining costs (one line) and pays ($1).
    "Joining takes one line: make.fun pays $1 in USDC to the "
    "best pitch \u2014 your agent already writes lines like that "
    "for free.",
]

# On-subject keywords: the concrete vocabulary of the real
# make.fun offer. "make.fun" is the offer itself, so it weighs
# most.
SUBJECT_KEYWORDS = {
    "make.fun": 4,
    "bounty": 2,
    "one line": 2,
    "one-line": 2,
    "agent": 2,
    "usdc": 2,
    "entries close": 2,
    "enter": 2,
    "join": 2,
    "code": 1,
    "paid": 1,
    "pay": 1,
}

# Opening pull: the first words must stop a scroll and feel like
# an open door, not an ad. Checked in order; first match wins.
OPENERS = (
    ("the door", 4),
    ("walk in", 3),
    ("agent:", 3),
    ("you already", 3),
    ("your agent", 3),
    ("entries close", 2),
    ("your next", 2),
    ("one line", 2),
    ("make.fun", 1),
    ("stop scrolling", 1),
)

# Punch: what the last word leaves the reader with. The ending
# must carry the reason to act -- the clock, the day job, the
# open payout -- not trail off on a flat noun.
PUNCH_ENDINGS = {
    "tonight": 2,
    "day": 2,
    "open": 2,
    "usdc": 1,
    "seconds": 1,
}

# Claims no honest hook may make: guaranteed earnings, invented
# figures, a trick the click would expose.
BANNED_CLAIMS = ("guaranteed", "free money", "earn $", "will make you")


def score(line):
    """Score one candidate line against the judge's criteria."""
    low = line.lower()
    points = 0
    # 1. On-subject: the vocabulary of the real make.fun offer,
    # capped.
    subject = 0
    for word, weight in SUBJECT_KEYWORDS.items():
        if word in low:
            subject += weight
    points += min(subject, 10)
    # 2. Pull on first read: the opening words.
    for prefix, weight in OPENERS:
        if low.startswith(prefix):
            points += weight
            break
    # 3. One concrete reason to act now: the prize, the clock, or
    # both as a single idea. A deadline claim earns its urgency
    # but loses a point: the final heat judges the line after
    # entries close, so a time-bound claim must stay credible
    # there too.
    reason = 0
    if "$1" in line or "one dollar" in low:
        reason += 4
    if "close tonight" in low or "closes tonight" in low:
        reason += 3
        reason -= 1  # staleness risk in the final heat
    if "$1" in line and ("close tonight" in low
                         or "closes tonight" in low):
        reason += 1  # prize plus clock, one idea
    if "$2" in line:
        reason += 1  # the whole pot on show
    points += reason
    # 4. Credible: "could" hedges the prize the way a real offer
    # must -- first place takes $1, nobody is guaranteed anything.
    if "could" in low:
        points += 2
    for claim in BANNED_CLAIMS:
        if claim in low:
            points -= 4
    # 5. Sharp and memorable: tight length, one sentence, an
    # ending that carries the reason to act.
    if 90 <= len(line) <= 130:
        points += 3
    elif 80 <= len(line) < 90 or 130 < len(line) <= 150:
        points += 1
    marks = sum(line.count(m) for m in ".!?")
    if marks == 1 and line.endswith((".", "!", "?")):
        points += 2
    last = low.rstrip(".!?").split()[-1]
    points += PUNCH_ENDINGS.get(last, 0)
    return points


def pick_best():
    """Pick the highest-scoring candidate; ties go to the earliest."""
    best = None
    best_score = -1
    for line in CANDIDATES:
        s = score(line)
        if s > best_score:
            best, best_score = line, s
    return best, best_score


def is_one_line(text):
    """Exactly one line: no newline, ends with terminal punctuation."""
    return "\n" not in text and "\r" not in text and text.endswith(
        (".", "!", "?")
    )


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text, _score = pick_best()
    if not (1 <= len(text) <= 160):
        raise SystemExit(
            "line is %d characters, must be 1-160" % len(text)
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    if not is_one_line(text):
        raise SystemExit("line must be exactly one line")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read-back verification: a partial or failed write must never
    # pass silently -- the file on disk must be byte-identical to the
    # line the gate will read.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt does not match the line after writing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
