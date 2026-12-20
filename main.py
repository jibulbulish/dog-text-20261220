# SPDX-License-Identifier: MIT
"""Dog text: denial, confession from inside the shoe, cheese bribe."""
import os
# Lowercase dog voice; the denial collapses instantly because the
# dog is literally texting from inside the evidence, then negotiates.
LINE = ("i did not eat the shoe. i am texting from inside the shoe. "
        "bring cheese and we never speak of this.")
assert 1 <= len(LINE) <= 160 and "\n" not in LINE
out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
open(out, "w", encoding="utf-8").write(LINE + "\n")
# Cheese is not a bribe; cheese is a legally binding settlement.
print(len(LINE), "chars ->", out)
