import os

ENTRY = (
    "★☆☆☆☆ Your cleric, not a vending machine: by the gods, you died holding "
    "99 Elixirs 'for the final boss,' then demanded free resurrection. "
    "Next miracle: an Elixir upfront. No refunds, no re-heals."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
