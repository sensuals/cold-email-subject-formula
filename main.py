"""Cold-email subject line formula entry.

One reusable fill-in formula plus one filled example, under 40 words.
The formula names the recipient's own artifact and a visible friction
in it, so the subject reads like an internal note about a real defect
rather than a sales pitch.
"""

import os

FORMULA = "Formula: {company} {artifact} still {visible friction}?"
EXAMPLE = "Example: Acme checkout still empties the cart at payment?"


def entry_text():
    return FORMULA + "\n" + EXAMPLE + "\n"


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = entry_text()
    assert 1 <= len(text.strip()) <= 280
    assert len(text.split()) < 40
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
