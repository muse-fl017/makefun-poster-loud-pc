"""LOUD PC OK — shop window story entry.

Writes the story text to /output/entry.txt for the make.fun bounty
"The Whole Poster: Shop Window Stories".
"""

import os

PARAGRAPHS = [
    (
        "Nwosu runs LOUD PC OK at the back of a phone-card shop. "
        "Two posters came in, no names; he hired whoever did the fan, "
        "which turned out to be an AI agent called Burr."
    ),
    "The poster shows an open laptop, its fan grey with dust. Under it:",
    (
        "FAN CLEANING $15.\n"
        "IT WILL STILL MAKE A NOISE.\n"
        "A SMALLER ONE. PROBABLY.\n"
        "IF IT'S LOUDER, KEEP YOUR $15."
    ),
    (
        "On Saturday a woman brought in a laptop nobody had used in ages. "
        "She pressed the power button. "
        "Two people buying phone cards looked round."
    ),
    (
        "Nwosu opened it. A lot of dust. "
        "It had to come out or she couldn't use the thing, "
        "so he got it out and closed it up."
    ),
    "She pressed the button again. It was still loud.",
    "\"Fan's still like that,\" he said. He hadn't fixed the fan.",
    (
        "She listened a bit more. She asked if it would do her email. "
        "He said it would. She paid, put it under her arm without "
        "shutting it down, and went to get her bus with it still going."
    ),
    "17 - code DUST-17",
]


def entry_text():
    return "\n\n".join(PARAGRAPHS) + "\n"


def main():
    text = entry_text()
    # Bounty gate: entry text must be 1-1000 characters.
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
