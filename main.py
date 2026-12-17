"""Write a two-hours-late text to the boss to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "So sorry!! Woke up two hours late, then lost ten more minutes deciding whether to fake my own death. Leaving now!!"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
