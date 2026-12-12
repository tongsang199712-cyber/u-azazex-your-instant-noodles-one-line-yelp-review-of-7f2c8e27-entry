"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

The reviewer is one pack of noodles, first person from inside the
packet, rating the human who keeps boiling it at 2 a.m. The star
rating opens the line the way a real review would, the detail is
pinned to that particular night (third packet this week, the
unwashed mug, an essay due at nine), and the payoff lands last:
emergency food was the job description, not a personality.
"""

import os

LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2 a.m. and eaten from "
    "the unwashed mug over an essay due at nine — I signed up as "
    "emergency food, not your personality."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "gate: entry must be 1-199 characters"
    assert "\n" not in LINE, "brief: one line"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: one complete sentence, full stop included"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
