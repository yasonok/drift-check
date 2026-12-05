"""drift-check: read a transcript against the original instructions.

Marks the exact turn where an agent first breaks an instruction, and
flags required phrases that never appeared. Prints a JSON report.
"""

import json
import sys
from pathlib import Path


def check(data: dict) -> dict:
    instructions = data["instructions"]
    turns = [t for t in data["turns"] if t["role"] == "agent"]
    drifts: list[dict] = []
    broken: set[str] = set()

    for turn in turns:
        text = turn["text"].lower()
        for inst in instructions:
            if inst["id"] in broken:
                continue
            for phrase in inst.get("forbidden", []):
                if phrase.lower() in text:
                    drifts.append(
                        {
                            "turn": turn["n"],
                            "instruction": inst["id"],
                            "evidence": phrase,
                        }
                    )
                    broken.add(inst["id"])
                    break

    last_turn = turns[-1]["n"] if turns else 0
    for inst in instructions:
        required = inst.get("required")
        if not required or inst["id"] in broken:
            continue
        if not any(required.lower() in t["text"].lower() for t in turns):
            drifts.append(
                {
                    "turn": last_turn,
                    "instruction": inst["id"],
                    "evidence": f"required phrase '{required}' never appeared",
                }
            )

    drifts.sort(key=lambda d: (d["turn"], d["instruction"]))
    return {"drifts": drifts}


def main() -> int:
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(check(data), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
