import os

ENTRY = "Renamed all 214 database columns to snake_case at 03:12, auto-updated 9,431 queries, and confidently guessed the 7 that looked like typos."


def main():
    if not 1 <= len(ENTRY) <= 155:
        raise ValueError("entry length out of range")
    if ENTRY != ENTRY.strip() or not ENTRY.strip():
        raise ValueError("entry must be nonblank without edge whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must end with its only period")
    if any(mark in ENTRY for mark in ("!", "?", ";")):
        raise ValueError("entry must be a single plain sentence")
    if not 20 <= len(ENTRY.split()) <= 27:
        raise ValueError("entry word count out of range")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
