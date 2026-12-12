"""Entry program: one instant-noodles Yelp review for make.fun."""
from pathlib import Path

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 2:07 a.m., third packet this week: he dresses "
    "three dogs for a living and eats me dry over the sink, in the dark, "
    "so the smallest won't beg."
)


def get_line():
    # True household: a pet-clothing shop, three dogs dressed daily;
    # the smallest is 1.75 kg and begs at any crinkle.
    if not 1 <= len(LINE) <= 199:
        raise ValueError("line must be 1-199 characters")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
