import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 He hoards 47 healing potions 'for the "
    "final boss', dies to a tutorial slime at full health, then blames my "
    "hitbox; I have seen the pause menu more than the kingdom he swore "
    "to save."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
