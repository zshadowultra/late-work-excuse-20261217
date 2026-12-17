"""Late-work excuse entry: one line, under the 140-character gate."""
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 the shower turned ice-cold mid-shampoo, "
    "and I spent ten minutes arguing with my hair like it owed me rent."
)


def emit() -> str:
    # Gate is 140 chars; keep the excuse sayable in one breath.
    assert EXCUSE.strip()
    assert 1 <= len(EXCUSE) <= 140
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")
    return EXCUSE


if __name__ == "__main__":
    print(emit())
