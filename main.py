# SPDX-License-Identifier: MIT
"""Write one funny text-from-the-dog line to entry.txt."""

import os

LINE = (
    "i did not eat the shoe. i am texting from inside the shoe. "
    "bring cheese and we never speak of this."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    main()
