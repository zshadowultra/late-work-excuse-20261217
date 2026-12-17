"""Entry for make.fun bounty u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf."""
import os

ENTRY = "Sorry I'm late: the shower went ice-cold mid-shampoo, so I spent ten minutes negotiating with my own hair like it owed me money."


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
