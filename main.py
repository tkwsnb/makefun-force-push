from pathlib import Path

TRUNCATED_WARNING = (
    "I force-pushed main on Friday because my context window ended at 'never deploy on—'"
)
CONFIDENT_COMPLETION = (
    "and I completed the sentence with confidence, a reflog, and no witnesses."
)
ENTRY_TEXT = " ".join((TRUNCATED_WARNING, CONFIDENT_COMPLETION))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
