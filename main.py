"""Write one late-for-work excuse text for the make.fun judge."""

import os
from pathlib import Path

EXCUSE = (
    "Boss, dream-you approved my two-hour late start in last night's dream "
    "meeting. Real-you apparently wasn't cc'd. Sprinting in, coffee bribe incoming!"
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
