"""Write the one line said to an alarm clock to /output/entry.txt."""

import os

# Final line, tightened from the draft in NOTES.md: contractions keep it
# half-asleep, and the last beat reverses who is late.
LINE = (
    "Nine more minutes: no shower, no breakfast, no dignity — "
    "23 minutes saved, so I'm technically early. Wake me when I'm late."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
