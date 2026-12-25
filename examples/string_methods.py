"""Turn a title into a file name with string methods and the `string` module."""

import string
import sys

ALLOWED = string.ascii_lowercase + string.digits


def to_words(title: str) -> list[str]:
    """Split a title into lowercase words made of English letters and digits.

    Other characters are dropped, including the apostrophes used in Uzbek:
    "O'rganish rejasi" becomes ["organish", "rejasi"].
    """
    words = []
    for part in title.lower().replace("-", " ").replace("_", " ").split():
        word = "".join(char for char in part if char in ALLOWED)
        if word:
            words.append(word)
    return words


def kebab_case(title: str) -> str:
    """Return a name for a document: "Learning plan" becomes "learning-plan"."""
    return "-".join(to_words(title))


def snake_case(title: str) -> str:
    """Return a name for a Python file: "Learning plan" becomes "learning_plan"."""
    return "_".join(to_words(title))


def main() -> None:
    # The first argument is the title: `python3 examples/string_methods.py "My notes"`
    title = sys.argv[1] if len(sys.argv) > 1 else "O'rganish rejasi"
    if not to_words(title):
        sys.exit("The title needs at least one English letter or digit.")
    print(f"Title:       {title}")
    print(f"Document:    {kebab_case(title)}.md")
    print(f"Python file: {snake_case(title)}.py")


if __name__ == "__main__":
    main()
