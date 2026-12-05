# drift-check

Reads a session transcript against the original instructions and marks the exact turn where the agent drifted.

The skill itself is [`skills/drift-check/SKILL.md`](skills/drift-check/SKILL.md).

## The failure mode: The agent drifts

A long session runs for hours. Somewhere in the middle, the agent quietly stops following the original instructions. Nobody notices until the damage is done.

## What it does

drift-check reads the transcript against the original instructions and marks the exact turn where the drift started. Write the instructions down first — each one with the exact words that mark a violation — then check every agent turn in order. The first violation is the drift point. Required instructions are checked at the end: if a required phrase never appeared, the drift is marked at the last turn.

## Installation (30-second setup)

```bash
git clone https://github.com/yasonok/drift-check.git
cd drift-check
cp -r skills/* ~/.claude/skills/
```

That is it. The skill is one folder with a `SKILL.md` file. Copy it into
your skills directory and it is ready.

To run the checks that prove the worked example works:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m pytest
.venv/bin/ruff check .
```

## Worked example

Fixture: `tests/fixtures/drift-check/transcript.json` — three instructions and six turns. The instructions forbid posting to Facebook and mentioning prices, and require the agent to confirm before spending.

Run: `python skills/drift-check/scripts/drift.py tests/fixtures/drift-check/transcript.json`

Expected output (`tests/fixtures/drift-check/expected-drifts.json`): three drift points. Turn 4 breaks the Facebook rule. Turn 5 breaks the price rule. The confirmation rule is never met, so it is marked at the last turn, turn 6.

## License

MIT. See [LICENSE](LICENSE).
