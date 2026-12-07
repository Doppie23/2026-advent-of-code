import re
import numpy as np

with open("./input/day07.txt") as f:
    rows = f.read().strip().splitlines()

names = {}


def idx(n):
    return names.setdefault(n, len(names))


eqs = []
for row in rows:
    if m := re.match(r"([A-Z]+) is at (-?\d+),(-?\d+)$", row):
        n, x, y = m.groups()
        eqs.append(([(n, 1)], (int(x), int(y))))
    elif m := re.match(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", row):
        n, x, y, b = m.groups()
        eqs.append(([(n, 1), (b, -1)], (int(x), int(y))))
    elif m := re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", row):
        n, a, b = m.groups()
        eqs.append(([(n, 2), (a, -1), (b, -1)], (0, 0)))

for terms, _ in eqs:
    for n, _ in terms:
        idx(n)

A = np.zeros((len(eqs), len(names)))
Rhs = np.zeros((len(eqs), 2))
for r, (terms, rhs) in enumerate(eqs):
    for n, c in terms:
        A[r, idx(n)] += c
    Rhs[r] = rhs

sol, *_ = np.linalg.lstsq(A, Rhs, rcond=None)


for n in ("SHOVEL", "X"):
    x, y = sol[idx(n)]
    print(f"{int(np.ceil(x))},{int(np.ceil(y))}")
