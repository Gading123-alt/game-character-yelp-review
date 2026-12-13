import os

ENTRY = (
    "★☆☆☆☆ He fed me to the same spike pit 47 times, left me facing a wall on "
    "stream for 6 hours, then overwrote our only save — respawn is not consent."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
