#!/usr/bin/env python3
"""Best One Line of Python -- entry program.

Writes a single line of Python to /output/entry.txt. The line itself is
the entry: an 8-queens solver that enumerates every solution with one
permutations + diagonal filter, then draws the first solution as a board.
This program only delivers that line, deterministically, to the file the
gate reads. It uses the standard library only (itertools) and no network.
"""

import os

# The entry: one line of Python (280 characters). Raw string so the \n
# escapes inside the line stay literal backslash-n in the delivered text.
ONE_LINER = r"[print(f'{len(s)} solutions, first:\n'+'\n'.join(''.join('Q' if b[i]==j else '.' for j in range(8)) for i in range(8))) for s in [[b for b in __import__('itertools').permutations(range(8)) if all(b[i]-b[j] not in (0,i-j,j-i) for i in range(8) for j in range(i))]] for b in [s[0]]]"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ONE_LINER + "\n")
    # Self-check the delivered file: one line, 1-500 chars, valid Python.
    # compile() catches a broken one-liner before the grader ever sees
    # it, and the newline count pins the delivery to exactly one line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        delivered = f.read()
    assert delivered.count("\n") == 1 and 1 <= len(delivered) - 1 <= 500
    compile(delivered.rstrip("\n"), "<entry>", "exec")
    print(ONE_LINER)


if __name__ == "__main__":
    main()
