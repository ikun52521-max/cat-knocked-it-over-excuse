"""The cat's own excuse, delivered as a single line."""

from pathlib import Path

DEFENSE = (
    "I merely tapped your water glass to check if it was empty; it chose drama, "
    "sprinted off the counter, and now you're interrogating the only witness with whiskers."
)


def present() -> None:
    if not 1 <= len(DEFENSE) <= 280 or "\n" in DEFENSE:
        raise ValueError("defense must be one line of 1-280 characters")
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(DEFENSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    present()
