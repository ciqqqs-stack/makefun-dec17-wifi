"""Emit the Wi-Fi router's confession for this bounty.

Running the module writes the line, plus a trailing newline, into
entry.txt inside the MAKEFUN_OUTPUT_DIR directory, which defaults
to /output.
"""

import os
from pathlib import Path

ENTRY = "Confession: I fake my midnight death, because one more 'last episode' at 2 a.m. and the smart fridge and I are both quitting."


def main() -> None:
    """Write the router's confession to the output directory."""
    assert 1 <= len(ENTRY) <= 280, "wifi entry length drifted"
    assert "\n" not in ENTRY, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
