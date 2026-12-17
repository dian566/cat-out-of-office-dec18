#!/usr/bin/env python3
"""Cat's Out-of-Office — make.fun entry.

Brief: ONE line, 1 to 200 characters: the out-of-office email
auto-reply a cat sets up while its owner is away on vacation.
A deadpan comedy judge compares lines pairwise on, in order:
fitting the subject, actually being funny, sounding like a cat
(its habits, priorities and sense of self-importance) rather
than a generic office worker, a quick clean punch, and freshness
over the usual cat-joke clichés.

Drafting notes: the crowded field will be nap schedules, "my
human is away, I run the house now", and puns. This line keeps
the auto-reply frame but gives the cat one specific, physical
act of office work: it reviewed the incoming email and knocked
it off the desk, the way a cat handles anything left near an
edge. Meetings being cancelled is the cat exercising authority
it was never granted, and the closing escalation path — shake
the treat bag — is a priority only a cat would publish as the
official urgent-contact method. Three flat statements, no pun,
and the joke is in the cat's complete confidence that this is
a reasonable handover note.
"""

from pathlib import Path

ENTRY = (
    "Auto-reply: my human is on vacation and left me in charge. "
    "I reviewed your email and knocked it off the desk. "
    "Meetings are cancelled; for urgent matters, shake the treat bag."
)

MAX_CHARS = 200  # gate limit: /output/entry.txt holds 1 to 200 characters
OUT_FILE = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Gate the entry against the brief before it is emitted."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    # Every beat of the joke must survive an edit: the auto-reply
    # frame, the cat left in charge, the email knocked off the
    # desk, the cancelled meetings, and the treat-bag escalation.
    for required in ("Auto-reply:", "my human is on vacation",
                     "left me in charge",
                     "knocked it off the desk",
                     "Meetings are cancelled",
                     "shake the treat bag"):
        if required not in line:
            raise ValueError(f"entry lost a premise beat: {required!r}")
    if not line.endswith("shake the treat bag."):
        raise ValueError("the punchline must land on the final phrase")
    # No cat puns: the brief rewards freshness over cliché.
    for pun in ("purr", "cat-titude", "pawsome", "meow"):
        if pun in line.lower():
            raise ValueError(f"entry slipped into a cliché pun: {pun!r}")
    # Plain ASCII, no links or mentions: nothing to distract the judge.
    if not line.isascii():
        raise ValueError("entry must stay plain ASCII")
    if "http" in line or "@" in line:
        raise ValueError("entry must not carry links or mentions")
    line.encode("utf-8")  # must round-trip as UTF-8
    return line


def main() -> None:
    text = validate(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
