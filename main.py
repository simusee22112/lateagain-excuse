import os

TEXT = (
    "LateAgain turns morning panic into polish: tap once for a boss-ready "
    "excuse — “My alarm and my calendar are in a custody battle, and "
    "neither showed up” — pick sincere, funny, or gloriously unhinged, "
    "copy it in one tap, and send it before your coffee cools. Download "
    "LateAgain and be fashionably late, never speechlessly late."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
