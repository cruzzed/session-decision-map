#!/usr/bin/env python3
import json
import os
import sys
from pathlib import Path


def read_skill_body(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"Skill has no YAML frontmatter: {path}")

    try:
        frontmatter_end = lines.index("---", 1)
    except ValueError as error:
        raise ValueError(f"Skill has unterminated YAML frontmatter: {path}") from error

    body = "\n".join(lines[frontmatter_end + 1 :]).strip()
    if not body:
        raise ValueError(f"Skill body is empty: {path}")
    return body


def main():
    sys.stdin.read()
    kimi_code_home = Path(os.environ.get("KIMI_CODE_HOME", "~/.kimi-code")).expanduser()
    skill_path = kimi_code_home / "skills" / "session-decision-map" / "SKILL.md"
    skill_body = read_skill_body(skill_path)
    context = (
        "Apply the following user-global session-map instructions to this turn. "
        "These instructions do not replace the user's request.\n\n"
        f"{skill_body}"
    )
    print(
        json.dumps(
            {"hookSpecificOutput": {"additionalContext": context}},
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
