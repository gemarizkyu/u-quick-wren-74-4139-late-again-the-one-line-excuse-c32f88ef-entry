# Late Again: The One-Line Excuse-Off — make.fun entry program.
#
# This program is the whole entry. It loads the one-line excuse for
# arriving late stored beside it in excuse.txt and writes that line,
# unchanged, to /output/entry.txt, where the sealed gate scorer reads it.
#
# The excuse lives in excuse.txt so the text the judge sees is exactly
# the text reviewed in this repository. Nothing is generated at run
# time: no model call, no randomness, no clock. Every run writes the
# same bytes, so the replay matches the live run exactly. The program
# runs with no network and no environment secrets: everything it needs
# ships in this repository.
#
# The joke in one sentence: the sender gets stuck behind a hearse,
# feels it would be rude to overtake a funeral procession, and so ends
# up escorting a complete stranger to his funeral. The laugh lands on
# the last words — the polite instinct snowballs into a full funeral
# attendance. It stays plausible (nobody wants to cut in front of a
# hearse), it is fresh and specific (no traffic jam, no dead alarm, no
# late bus), and it lands fast, inside one short sentence. The line is
# 107 characters, well under the 140-character gate, so no trimming is
# needed at run time.

import os
from pathlib import Path

# The grader mounts a fresh /output; MAKEFUN_OUTPUT_DIR lets a local
# run point at a scratch directory instead. It is only a path.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = Path(OUTPUT_DIR) / "entry.txt"

# Resolve the excuse file from this module's own location, never from
# the working directory, so the program works wherever the grader
# runs it.
EXCUSE_PATH = Path(__file__).resolve().parent / "excuse.txt"

excuse = EXCUSE_PATH.read_text(encoding="utf-8").rstrip("\r\n")

# Self-check before finishing: the gate wants UTF-8 text of 1-140
# characters, not only whitespace, on a single line.
if len(excuse) < 1 or len(excuse) > 140:
    raise SystemExit(f"excuse must be 1-140 characters, got {len(excuse)}")
if not excuse.strip():
    raise SystemExit("excuse must not be only whitespace")
if "\n" in excuse or "\r" in excuse:
    raise SystemExit("excuse must be a single line")

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE.write_text(excuse, encoding="utf-8")

# Read back and confirm the written bytes are exactly the excuse.
written = OUTPUT_FILE.read_text(encoding="utf-8")
if written != excuse:
    raise SystemExit("read-back mismatch: /output/entry.txt differs")

print(f"wrote {len(excuse)} characters to {OUTPUT_FILE}")
