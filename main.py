"""Write one Yelp-style review from a game character about its player."""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Three hours sculpting my cheekbones, "
    "then 80 hours in a full helmet answering to xX_Dave_Xx "
    "\u2014 my face is an unverified rumor. Would not be created again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
