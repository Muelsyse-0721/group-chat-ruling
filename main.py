"""Write the group-chat-ending reply to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Motion passed: we meet at six, whoever argued loudest brings dessert, "
    "and this chat is now legally a menu."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
