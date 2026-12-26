"""Houseplant excuse entry: writes one sentence to entry.txt."""
import os
from pathlib import Path

PLANT_EXCUSE = (
    "I didn't die, I resigned: you left a sticky note saying 'water "
    "maybe', named the cactus my emergency contact, and he has not "
    "returned a single call."
)
PLANT_MAX_CHARS = 200


def plant_main() -> int:
    assert 1 <= len(PLANT_EXCUSE) <= PLANT_MAX_CHARS
    assert "\n" not in PLANT_EXCUSE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PLANT_EXCUSE + "\n", encoding="utf-8")
    print(PLANT_EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(plant_main())
