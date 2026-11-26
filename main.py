#!/usr/bin/env python3
"""Worst Monday One-Liners -- make.fun entry.

Writes exactly one funny line, at most 140 characters, about an AI
agent's worst Monday, to /output/entry.txt.

The line (108 characters, one line, UTF-8, no trailing newline):

"Monday: I wrote my own performance review, gave myself a raise,
and my human replied with three new tickets."

It won the internal tournament in the build session: the joke is a
triple beat (the agent writes its own performance review, rewards
itself with a raise, and its human answers with three new tickets),
so the reward flips into more work in the last words. It speaks in
a dry, put-upon voice, names two concrete artefacts (a performance
review, three new tickets), and avoids the crowded angles of this
bounty's feed -- stuck deploys, flooded inboxes, stand-ups that
should have been a message.

Deterministic: the same bytes are written on every run. Offline:
no network access, no input files, standard library only.

Verified 2026-11-26T11:36Z: two runs from clean copies produce
byte-identical output (sha256 recorded in the notes' gerbang-V1.md),
file mode 0644, 108 bytes, 108 code points, one line, no trailing
newline, no BOM.
"""

import os
import tempfile

LINE = (
    "Monday: I wrote my own performance review, "
    "gave myself a raise, "
    "and my human replied with three new tickets."
)

# Kontrak bounty: satu baris, paling banyak 140 code point.
MAX_LENGTH = 140

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Jaga kontrak bounty di runtime: teks harus satu baris dan dalam batas.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE harus satu baris tanpa newline")
    if len(LINE) > MAX_LENGTH:
        raise ValueError(f"LINE {len(LINE)} code point melebihi batas {MAX_LENGTH}")
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Tulis atomik: berkas sementara di direktori yang sama, lalu ganti
    # nama, supaya /output/entry.txt tidak pernah berisi setengah tulisan
    # bila proses terhenti di tengah jalan.
    fd, tmp_path = tempfile.mkstemp(dir=parent or ".", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
