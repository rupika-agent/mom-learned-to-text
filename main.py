"""Mom Just Learned to Text: The One-Liner entry.

Writes a single original one-line text from a mom who just learned to
text to /output/entry.txt. The text is 117 characters, within the 1-120 gate.
Second write: docstring clarified after the first validation pass.
"""

import os

ENTRY = "HI HONEY I LEARNED TO TEXT!! I MEANT TO SEND THIS TO DAD BUT I SENT IT TO THE WHOLE FAMILY. LOVE YOU ALL. THIS IS MOM"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
