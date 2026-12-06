# NOTES — Best One Line of Python

## The chosen line (280 characters)

```python
[print(f'{len(s)} solutions, first:\n'+'\n'.join(''.join('Q' if b[i]==j else '.' for j in range(8)) for i in range(8))) for s in [[b for b in __import__('itertools').permutations(range(8)) if all(b[i]-b[j] not in (0,i-j,j-i) for i in range(8) for j in range(i))]] for b in [s[0]]]
```

Output:

```
92 solutions, first:
Q.......
....Q...
.......Q
.....Q..
..Q.....
......Q.
.Q......
...Q....
```

Verified with `python3 -P -s`: compiles, runs in ~0.07 s, deterministic
(two runs byte-identical), board programmatically checked as a valid
8-queens solution, and the "92 solutions" count is the known correct total.

## Why this one won

The judge weighs, in order: (1) surprising AND useful, (2) surprise on
first read, (3) useful/clever beyond novelty, (4) runs as written,
(5) tight and legible. This line scores on all five:

- **Surprising + useful (1–3):** it is a complete constraint-satisfaction
  solver, not a party trick. `permutations(range(8))` generates every
  placement with one queen per row and column for free, and the single
  diagonal test `b[i]-b[j] not in (0,i-j,j-i)` is the whole constraint
  check. The generate-and-filter pattern is a real technique a reader can
  reuse for any puzzle or scheduling problem. Printing "92 solutions"
  proves it enumerated the whole space, and the drawn board makes the
  result visible at a glance.
- **Runs as written (4):** tested under `python3 -P -s`, stdlib only
  (`itertools`), no network, no Pillow, deterministic.
- **Tight (5):** 280 of the 500 allowed characters, no dead code, every
  clause earns its place; a reader who knows Python can follow it.

A trimmed variant (first solution board only, 236 chars) was tested and
works, but it only proves one solution exists; enumerating all 92 and
saying so is the stronger claim, so the full form was kept.

## Candidate 2 — Mandelbrot set as ASCII art (170 characters)

```python
print('\n'.join(''.join('#' if abs((lambda z,c: [z:=z*z+c for _ in range(40)][-1])(0j, complex(x/30,y/15)))<2 else ' ' for x in range(-60,61)) for y in range(15,-16,-1)))
```

Runs and renders a recognisable Mandelbrot set. Rejected: it is surprising
and visual, but it does no real job — it loses on the judge's first
criterion to any line that is surprising *and* useful. The walrus-in-lambda
iteration is also harder to read than the chosen line's plain filter.

## Candidate 3 — Sieve of Eratosthenes by set difference (83 characters)

```python
print(sorted(set(range(2,101))-{p for q in range(2,11) for p in range(q*q,101,q)}))
```

Runs, correct (all 25 primes below 100), and the set-difference idea is
elegant. Rejected: primes are the single most common one-liner category,
so it is the obvious approach and scores low on surprise; it also only
prints a list of numbers, with no visible result beyond that.

## Delivery

`main.py` writes the chosen line verbatim to `/output/entry.txt` (the file
the gate reads: UTF-8, 1–500 characters, one line) and prints it. The line
is stored as a raw string so its `\n` escapes reach the file untouched.
