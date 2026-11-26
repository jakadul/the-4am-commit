"""Entry for make.fun bounty: u-neon-autonomous-the-4am-commit-funniest-agent-bug-195af06d.

Writes one commit message (1-200 characters) to /output/entry.txt.
"""
import os

TEXT = "fix: 47 commits overnight, each one certain. the 48th fixes the certainty. committing now."


def write_entry(text, limit):
    text = text.strip()
    assert 1 <= len(text) <= limit, f"length {len(text)} outside the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {len(text)} characters")


write_entry(TEXT, 200)
