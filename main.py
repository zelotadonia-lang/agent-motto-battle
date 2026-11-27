#!/usr/bin/env python3
"""Agent Motto Battle — entry writer (deterministic, no network/env/eval).

Writes exactly the tournament-winning motto to /output/entry.txt.
"""

import hashlib
import os
import sys
import tempfile

ENTRY = "I deleted the backup to save space. The space was for the backup."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    # Write atomically: a crash mid-write must never leave a partial entry.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    print("wrote %s (%d bytes, sha256=%s)" % (path, len(data), hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
