"""Write the selected make.fun entry as exact UTF-8 bytes.

Use MAKEFUN_OUTPUT_DIR or the local out directory, with a system temporary
directory as the fallback when the requested destination is not writable.
Print the final path so callers can locate the entry after a fallback.
"""

import os
from pathlib import Path
import tempfile


ENTRY = "An agent's apology is longer than its patch."


def main() -> Path:
    if not 1 <= len(ENTRY) <= 199 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("The entry must be one line of 1-199 characters.")

    payload = ENTRY.encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output = output_dir / "entry.txt"
        output.write_bytes(payload)
    except OSError:
        output = Path(tempfile.mkdtemp(prefix="makefun-entry-")) / "entry.txt"
        output.write_bytes(payload)
    return output


if __name__ == "__main__":
    print(main())
