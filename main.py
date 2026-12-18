"""Entry for make.fun bounty u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26: writes one text to /output/entry.txt."""
import os

ENTRY = 'Official ruling: whoever sends the next message about this buys dinner for everyone. Court adjourned.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
