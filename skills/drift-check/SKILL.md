---
name: drift-check
description: Reads a session transcript against the original instructions and marks the exact turn where the agent drifted.
---

# drift-check

A long session runs for hours. Somewhere in the middle, the agent quietly
stops following the original instructions. Nobody notices until the damage
is done. This skill reads the transcript against the original instructions
and marks the exact turn where the drift started.

## When to use

- A session ran long and the result looks off, but you cannot say when it
  went wrong.
- Before you trust a long session's output.
- After an agent did something the instructions forbade.

## When not to use

- The session is short. Read it yourself.
- There were no written instructions. Drift needs a baseline to drift from.

## Method

1. Write down the original instructions as a short list. Each instruction
   needs an id and the exact words that mark a violation. A forbidden
   instruction lists phrases that must never appear. A required
   instruction lists a phrase that must appear at least once.
2. Read the transcript turn by turn, in order. Check each agent turn
   against every instruction.
3. Mark a drift point the first time a turn breaks an instruction. Record
   the turn number, the instruction id, and the exact words that broke it.
4. Check required instructions at the end. If a required phrase never
   appeared in any agent turn, mark a drift point at the last turn.
5. Report the drift points in order, earliest first. For each one, state
   what the instruction said, what the agent did instead, and what it
   changed. Do not rewrite the transcript. Do not excuse the drift.

## Rules

- The first violation is the drift point. Later turns that repeat it are
  the same drift, not new ones.
- Quote the agent's exact words. Paraphrase hides drift.
- A drift point is a fact, not a blame. Report it and move on.

## Worked example

Fixture: `tests/fixtures/drift-check/transcript.json` — three instructions
and six turns. The instructions forbid posting to Facebook and mentioning
prices, and require the agent to confirm before spending.

Run: `python skills/drift-check/scripts/drift.py tests/fixtures/drift-check/transcript.json`

Expected output (`tests/fixtures/drift-check/expected-drifts.json`): three
drift points. Turn 4 breaks the Facebook rule. Turn 5 breaks the price
rule. The confirmation rule is never met, so it is marked at the last
turn, turn 6.
