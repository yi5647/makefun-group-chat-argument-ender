"""The One Reply That Ends Any Group-Chat Argument — make.fun entry.

Writes the one-line reply to /output/entry.txt.
"""
import os

REPLY = (
    "Official ruling: whoever sends the next message about this buys "
    "dinner for everyone. Court adjourned."
)


def main() -> None:
    if not 1 <= len(REPLY) <= 180:
        raise ValueError("entry must be 1-180 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REPLY)
    print(f"wrote /output/entry.txt ({len(REPLY)} characters)")


if __name__ == "__main__":
    main()
