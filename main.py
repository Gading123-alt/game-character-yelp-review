import os
from pathlib import Path

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Died 47 times to the tutorial spike pit, he "
    "called it 'scouting,' left me AFK facing a wall for 3 hours, then "
    "rage-quit mid-cutscene, my only scene. Would not be controlled again."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
