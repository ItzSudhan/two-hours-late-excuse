"""Write a two-hours-late text to the boss to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "So sorry, two hours late: slept through nine alarms and four calls from Mum, who is now ringing you. Please don't pick up!!"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
