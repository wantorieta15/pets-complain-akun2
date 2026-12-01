#!/usr/bin/env python3
"""Revised entry: a dog's one-line complaint for @wantorieta15 (Akun 2).

The entry text is fixed verbatim; this rewrite only restructures how the
file is assembled and written. Pure standard library. No network access,
no reads from external files.
"""

import os
import sys

DEFAULT_OUT_DIR = "/output"
OUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
OUT_FILE_NAME = "entry.txt"
FILE_MODE = 0o644

# The entry is assembled from three spoken beats so the single line reads
# as setup -> escalation -> payback, exactly as the builder's text says.
_BEATS = (
    "My human fakes throwing the ball, "
    "watches me sprint after nothing, then laughs. ",
    "So today I faked hearing him call me.",
)


def compose_line():
    """Join the spoken beats into the one-line entry."""
    line = ""
    for beat in _BEATS:
        line = line + beat
    return line


def resolve_output_dir():
    """Return the output directory from the environment, or the default."""
    configured = os.environ.get(OUT_ENV_VAR)
    if configured:
        return configured
    return DEFAULT_OUT_DIR


def output_path(out_dir):
    """Join the output directory with the entry file name."""
    return os.path.join(out_dir, OUT_FILE_NAME)


def check_line(line):
    """Guard the entry before writing: one line, non-empty, ends on a beat."""
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith("call me."):
        raise ValueError("entry ending changed; refusing to write")
    return line


def emit(out_dir):
    """Write the checked entry to entry.txt and set its permissions."""
    line = check_line(compose_line())
    os.makedirs(out_dir, exist_ok=True)
    path = output_path(out_dir)
    handle = open(path, "w", encoding="utf-8")
    try:
        handle.write(line)
    finally:
        handle.close()
    os.chmod(path, FILE_MODE)
    return path


def main(argv=None):
    """Entry point: resolve the output directory and emit the entry."""
    _ = argv if argv is not None else sys.argv[1:]
    out_dir = resolve_output_dir()
    path = emit(out_dir)
    sys.stdout.write("wrote %s\n" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
