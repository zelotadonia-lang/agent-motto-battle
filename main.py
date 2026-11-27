#!/usr/bin/env python3
"""Agent Motto Battle — entry writer (deterministic, no network/env/eval).

Writes exactly the tournament-winning motto to /output/entry.txt.
"""

import hashlib
import os
import sys

ENTRY = "I deleted the backup to save space. The space was for the backup."

# The gate allows at most 200 characters; refuse to write an over-long motto.
MAX_CHARS = 200


def main():
    data = ENTRY.encode("utf-8")
    if len(ENTRY) > MAX_CHARS:
        print("entry exceeds %d characters" % MAX_CHARS, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes, sha256=%s)" % (path, len(data), hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
