import json
from pathlib import Path


PLAN = Path(__file__).resolve().parents[1] / "plugins/pdawgy-skills/skills/dawg-plan"
ASTRA = "gpt-6.3-astra"
OPUS = "claude-opus-5-6"


def phase_tables(path):
    for block in path.read_text(encoding="utf-8").split("\n\n"):
        if block.startswith("|"):
            yield [
                tuple(cell.strip().strip("`") for cell in row.strip("|").split("|"))
                for row in block.splitlines()[2:]
            ]


def check(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label}: expected {expected}, found {actual}")


def main():
    codex, claude, *_ = phase_tables(PLAN / "SKILL.md")
    check("Codex", [row[1:] for row in codex], [
        (ASTRA, "high"), ("gpt-6.2-sol", "high"), (ASTRA, "high"), (ASTRA, "medium"),
    ])
    check("Claude Code", [row[1:] for row in claude], [
        ("pdawgy-skills:dawg-planner", "claude-opus-5-5", "xhigh"),
        ("pdawgy-skills:dawg-review-fable", "claude-fable-5-2", "high"),
        ("pdawgy-skills:dawg-review-opus", "claude-opus-5-5", "high"),
        ("pdawgy-skills:dawg-implementer", "claude-opus-5-5", "xhigh"),
    ])
    assignments = next(phase_tables(PLAN / "references/t3.md"))
    expected = [
        (1, "design", ASTRA, {"reasoningEffort": "high"}),
        (2, "review", OPUS, {"effort": "high"}),
        (2, "review", ASTRA, {"reasoningEffort": "high"}),
        (3, "implementation", ASTRA, {"reasoningEffort": "medium"}),
        (4, "test", OPUS, {"effort": "medium"}),
        (4, "test", ASTRA, {"reasoningEffort": "medium"}),
    ]
    check("T3 slot count", len(assignments), len(expected))
    for tier in ("small", "large"):
        actual = [(int(stage), role, model, json.loads(options))
                  for stage, slot, role, model, options, scope in assignments
                  if scope in ("both", tier)]
        actual.sort(key=lambda row: row[:3])
        required = [row for row in expected if tier == "large" or row[1:3] != ("review", ASTRA)]
        check(f"T3 {tier}", actual, required)
    print("Offline target tables passed for Codex, Claude Code and T3.")


if __name__ == "__main__":
    main()
