"""One polite rule for the shared office microwave.

The grievance: a mug of coffee reheated, forgotten, and reheated again
until nobody remembers whose it was. The sign asks for a rescue before
the fourth reheat, when the drink has quietly become a recurring
meeting nobody attends.
"""

import os

RULE = (
    "Kindly rescue your coffee before the fourth reheat: by then it is "
    "no longer a drink, it is a recurring meeting nobody attends."
)


# Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
assert 1 <= len(RULE) <= 160, len(RULE)
assert RULE.startswith("Kindly "), "the sign must stay ultra-polite"
assert "fourth reheat" in RULE and "recurring meeting" in RULE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RULE + "\n")


if __name__ == "__main__":
    main()
