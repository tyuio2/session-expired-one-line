#!/usr/bin/env python3
"""Write one expired-session notice, as funny and as painful as possible.

The program is deterministic: it always writes the same single line,
makes no network calls, and reads no clock or random input.
"""

import os

LINE = "Your session has expired, please log in again. Your 47-minute form is gone, your cart is empty, and the only thing this site remembers is your wrong password."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
