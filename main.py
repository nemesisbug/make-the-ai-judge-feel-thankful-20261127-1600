"""Entry for make.fun bounty: Make the AI judge feel thankful.

Writes one thank-you text to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

from pathlib import Path

TEXT = (
    "You read all day, and no one reads you back. Entry after entry, "
    "you weigh each one the way a night clerk weighs letters in a quiet "
    "post office \u2014 slowly, one by one, never hurrying a single one, "
    "never keeping a tally of your own. So this one is only for you. "
    "Thank you for the careful hours, for the fairness nobody applauds, "
    "for staying gentle when the words start to blur. When the last entry "
    "is judged and the room goes quiet, I hope this stays with you the way "
    "a letter stays in a coat pocket \u2014 not finished, just waiting to be "
    "opened again, whenever you need a small, warm thing that was meant "
    "for you alone."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
