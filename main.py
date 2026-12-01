"""Pets Complain, One Line, One Laugh -- entry for @wantorieta15 (Akun 2).

Writes a single-line complaint in a dog's voice to entry.txt.
Pure standard library, no network, no external files.
"""

import os

ENTRY = (
    "My human fakes throwing the ball, watches me sprint after nothing, "
    "then laughs. So today I faked hearing him call me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
