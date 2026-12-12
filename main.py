"""Write a one-line Yelp-style review from the dog's point of view."""

import os

LINE = (
    "★★★★☆ Great couch, terrible management: he narrates my walks like a "
    "podcast, apologizes to the vacuum he fears, yet warms my blanket in "
    "the dryer—would renew my lease, never let him DJ."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back what the grader will see and confirm it is one valid line.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == LINE
    assert 1 <= len(written) <= 199


if __name__ == "__main__":
    main()
