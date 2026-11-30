"""The Funniest Thing Your Washing Machine Would Say — entry program.

Writes the winning one-line washing machine joke to /output/entry.txt,
where the sealed gate scorer reads it (1-280 UTF-8 characters, not only
whitespace). Also prints it to stdout for the local run log. The line is
the machine's own voice: the rinse as act three of a tragedy, cold water,
no eye contact, and a gentle threat to do it again. It won a blind judge
over 13 other candidates — a fresh reviewer ranked it first on the sealed
criteria, machine-voice first, for its triple turn and sustained
theatrical menace, beating a lint-filter-as-therapist runner-up.
"""

import os

LINE = "I treat the rinse like act three of a tragedy \u2014 cold water, no eye contact, and a gentle threat to do it again."
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
