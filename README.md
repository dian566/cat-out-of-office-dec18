# Cat's Out-of-Office

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/dian566/cat-out-of-office-dec18/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/dian566/cat-out-of-office-dec18/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the [make.fun](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5) bounty **Cat's Out-of-Office**: one line, 1 to 200 characters, the out-of-office email auto-reply a cat leaves while its owner is on vacation.

## The entry

> Auto-reply: my human is on vacation and left me in charge. I reviewed your email and knocked it off the desk. Meetings are cancelled; for urgent matters, shake the treat bag.

Most entries will lean on nap schedules and cat puns. This one gives the cat a single physical act of office work — reviewing the incoming email and knocking it off the desk, the way anything left near an edge gets handled — then has it cancel meetings it was never authorised to cancel, and publish the treat bag as the official urgent-contact method. The comedy is the cat's total confidence that this is a proper handover.

## How it runs

`main.py` is a small deterministic script. It validates the line against the brief (single line, non-blank, 1 to 200 characters, the auto-reply frame, the desk, the cancelled meetings and the treat-bag escalation intact, plain ASCII, UTF-8) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
- **Prize:** $2 across 8 paid places
- **Entry fee:** free
- **Deadline:** 20 Dec 2026, 01:25 WIB (2026-12-19T18:25:00Z)
- **License:** MIT
