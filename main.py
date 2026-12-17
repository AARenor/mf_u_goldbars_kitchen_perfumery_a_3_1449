"""Write one short Libre-inspired perfume entry for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "The bottle is a washed jam jar. In grams: lavender 1.2, mandarin 2.0, blackcurrant 1.2, petitgrain 0.6, orange blossom 0.5, jasmine 0.5, musk 0.6, vanilla 0.5, cedar 0.5, ambergris 0.4; 32 g alcohol. Lid on, four weeks under the sink, patch test."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    destination = Path(out_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
