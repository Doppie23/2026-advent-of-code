from dataclasses import dataclass

with open("./input/day09.txt") as f:
    g = f.read().strip().splitlines()

g = [[x for x in row] for row in g]


@dataclass
class Dir:
    n: bool
    e: bool
    s: bool
    w: bool


conns = {
    "#": Dir(False, False, False, False),
    ".": Dir(True, True, True, True),
    "|": Dir(True, False, True, False),
    "-": Dir(False, True, False, True),
    "F": Dir(False, True, True, False),
    "7": Dir(False, False, True, True),
    "L": Dir(True, True, False, False),
    "J": Dir(True, False, False, True),
}

dirs = {
    "|": [(1, 0), (-1, 0)],
    "-": [(0, 1), (0, -1)],
    "F": [(0, 1), (1, 0)],
    "7": [(0, -1), (1, 0)],
    "L": [(-1, 0), (0, 1)],
    "J": [(-1, 0), (0, -1)],
}

possible = dirs.keys()


def fit(r, c) -> list[str]:
    t = g[r - 1][c] if r - 1 >= 0 else "-"
    b = g[r + 1][c] if r + 1 < len(g) else "-"
    l = g[r][c - 1] if c - 1 >= 0 else "|"
    r = g[r][c + 1] if c + 1 < len(g[r]) else "|"

    dt = conns[t]
    db = conns[b]
    dl = conns[l]
    dr = conns[r]

    found = []
    for p in possible:
        d = conns[p]
        if (
            (t == "." or d.n == dt.s)
            and (r == "." or d.e == dr.w)
            and (b == "." or d.s == db.n)
            and (l == "." or d.w == dl.e)
        ):
            found.append(p)
    return found


# Follow path until we hit a "."
def walk(r, c, came) -> tuple[int, int]:
    nr, nc = r, c

    while True:
        fs = dirs[g[nr][nc]]
        nnr, nnc = next(
            (nr + dr, nc + dc) for dr, dc in fs if (nr + dr, nc + dc) != came
        )
        came = (nr, nc)
        nr, nc = nnr, nnc

        if g[nr][nc] == ".":
            return (nr, nc)


for part in range(1, 3):
    made_change = True
    while made_change:
        made_change = False
        for r, row in enumerate(g):
            for c, x in enumerate(row):
                if x != ".":
                    continue
                fits = fit(r, c)
                if len(fits) == 0:
                    continue
                if len(fits) == 1:
                    g[r][c] = fits[0]
                    made_change = True
                elif part == 2:
                    found = []

                    # get the pipe we are connecting to
                    start = [
                        (r + dr, c + dc)
                        for dr, dc in dirs[fits[0]]
                        if g[r + dr][c + dc] != "."
                    ]
                    if len(start) == 0:
                        continue

                    sr, sc = start[0]
                    er, ec = walk(sr, sc, (r, c))

                    for p in fits:
                        g[r][c] = p

                        # if we end up next to the currently placed
                        # pipe, and we can get to it from here
                        # its invalid, as it would cause a loop
                        if (r - er == 0 and abs(c - ec) <= 1) or (
                            c - ec == 0 and abs(r - er) <= 1
                        ):
                            can_reach = any(
                                (r + dr, c + dc) == (er, ec) for dr, dc in dirs[p]
                            )
                            if can_reach:
                                # would create a loop
                                continue

                        found.append(p)

                    if len(found) == 1:
                        g[r][c] = found[0]
                        made_change = True
                    else:
                        g[r][c] = "."

    cost = {
        "#": 0,
        ".": 0,
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    p1 = 0
    for r, row in enumerate(g):
        for c, x in enumerate(row):
            base = cost[x]
            p1 += base * (1 + r + 1000 * c)
    print(p1)
