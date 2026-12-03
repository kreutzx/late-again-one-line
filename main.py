import os

# Late-again excuse: the helper and the culprit turn out to be the same person.
ENTRY_TEXT = "Sorry I'm late again: I stopped to help my neighbour move house, and the neighbour was me, moving my start time."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
