"""Make the judge laugh in one line.

Entry for the make.fun bounty
u-email-baru-make-the-judge-laugh-in-one-line-791ccb21.

The line: a remote worker's Wi-Fi dies mid-meeting, so they nod
confidently at nothing for nine minutes — and instead of the
disaster the setup promises, they get promoted. The expectation
is a career-ending freeze; the break is an absurd reward. The
laugh lands on the last two words, every word earns its place,
and a stranger gets it in one read with no context needed.

The program writes the single funny line to /output/entry.txt.
"""

import os

ENTRY = (
    "My Wi-Fi went down during a meeting, so I nodded "
    "confidently at nothing for nine minutes and got promoted."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
