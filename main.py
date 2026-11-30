"""Washing machine one-liner entry.

Writes the funniest thing the washing machine would say to
/output/entry.txt. Standard library only.
"""

import os

TEXT = "You set me to delicates like I'm fragile. Relax — I only leak your secrets to the dryer."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
