"""One Sentence: The Lie You Tell Yourself Every Morning.

This program writes the small, familiar lie said at the edge of
the bed every morning: five more minutes. Not a grand resolution
and not a slogan, just the sentence that has been repeated so
often that the snooze button could recite it back word for word.

The detail that makes it recognisable is the history. The lie was
signed jointly, years ago, by the speaker and the alarm clock,
and neither party has honoured it since, yet both parties still
show up every morning and say it again with a straight face.

Running the script writes that one sentence to /output/entry.txt,
keeping it to a single sentence of at most 240 characters.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Five more minutes, I tell myself every morning, knowing the snooze "
    "button and I signed this lie together in 2019 and neither of us "
    "has honoured it since."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 240


def lie_ledger() -> str:
    """Return how long this particular morning lie has been running."""
    return "the same five minutes, promised daily since 2019, never delivered"


def snooze_witness() -> str:
    """Describe the other party to the long-running agreement."""
    return "a snooze button worn smooth by years of cheerful perjury"


def build_sentence() -> str:
    """Assemble the morning lie exactly as it will be judged."""
    line = (
        "Five more minutes, I tell myself every morning, knowing the snooze "
        "button and I signed this lie together in 2019 and neither of us "
        "has honoured it since."
    )
    assert lie_ledger().startswith("the same five")
    return line


def bedside_confession() -> str:
    """Add the confession muttered before the lie is told again."""
    return "the duvet hears it first, believes it least, and says nothing"


def check_sentence(line: str) -> None:
    """Guard the bounty rules: one sentence, at most 240 characters."""
    assert "\n" not in line, "the sentence must stay on one line"
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"
    assert len(line) <= CHAR_LIMIT, f"bad length: {len(line)}"


def main() -> None:
    sentence = build_sentence()
    assert sentence == ENTRY_TEXT
    check_sentence(sentence)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence + "\n", encoding="utf-8")
    print(f"wrote {len(sentence)} characters to {OUTPUT_PATH}")
    print(snooze_witness())


if __name__ == "__main__":
    main()
