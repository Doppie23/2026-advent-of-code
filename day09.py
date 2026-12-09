from dataclasses import dataclass
import sys


def main():

    with open("./input/day09.txt") as f:
        g = f.read().strip().splitlines()

    g = [[x for x in row] for row in g]

    @dataclass
    class Dir:
        n: bool
        e: bool
        s: bool
        w: bool

    dirs = {
        "#": Dir(False, False, False, False),
        ".": Dir(True, True, True, True),
        "|": Dir(True, False, True, False),
        "-": Dir(False, True, False, True),
        "F": Dir(False, True, True, False),
        "7": Dir(False, False, True, True),
        "L": Dir(True, True, False, False),
        "J": Dir(True, False, False, True),
    }

    possible = ["|", "-", "F", "7", "L", "J"]

    def fit(r, c) -> None | str:
        t = g[r - 1][c] if r - 1 >= 0 else "-"
        b = g[r + 1][c] if r + 1 < len(g) else "-"
        l = g[r][c - 1] if c - 1 >= 0 else "|"
        r = g[r][c + 1] if c + 1 < len(g[r]) else "|"

        dt = dirs[t]
        db = dirs[b]
        dl = dirs[l]
        dr = dirs[r]

        found = []
        for p in possible:
            d = dirs[p]
            if (
                (t == "." or d.n == dt.s)
                and (r == "." or d.e == dr.w)
                and (b == "." or d.s == db.n)
                and (l == "." or d.w == dl.e)
            ):
                found.append(p)
        if len(found) == 1:
            return found[0]
        return None

    made_change = True
    while made_change:
        made_change = False
        for r, row in enumerate(g):
            for c, x in enumerate(row):
                if x != ".":
                    continue
                new = fit(r, c)
                if new == None:
                    continue
                g[r][c] = new
                made_change = True
        s = "\n".join("".join(row) for row in g)
        # print(s)
        # input()

    def get_cost(g):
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
        return p1

    print(get_cost(g))

    conn = {"|": "NS", "-": "EW", "F": "ES", "7": "SW", "L": "NE", "J": "NW"}
    step = {"N": (-1, 0), "S": (1, 0), "E": (0, 1), "W": (0, -1)}
    opp = {"N": "S", "S": "N", "E": "W", "W": "E"}
    total = sum(x != "#" for row in g for x in row)

    def bad_loop(r, c):
        pos, came, n = (r, c), None, 0
        while True:
            t = g[pos[0]][pos[1]]
            if t == ".":
                return False

            d = next(d for d in conn[t] if d != came)

            pos = (pos[0] + step[d][0], pos[1] + step[d][1])
            came = opp[d]
            n += 1
            if pos == (r, c):
                return n < total

    def nxt(r, c):
        if c + 1 < len(g[r]):
            return dfs(r, c + 1)
        if r + 1 <= len(g):
            return dfs(r + 1, 0)
        return True

    def dfs(r, c) -> bool:
        if r == len(g):
            return True

        x = g[r][c]
        if x != ".":
            return nxt(r, c)

        # s = "\n".join("".join(row) for row in g)
        # print(s)
        # input()

        xt = g[r - 1][c] if r - 1 >= 0 else "-"
        xb = g[r + 1][c] if r + 1 < len(g) else "-"
        xl = g[r][c - 1] if c - 1 >= 0 else "|"
        xr = g[r][c + 1] if c + 1 < len(g[r]) else "|"

        dt = dirs[xt]
        db = dirs[xb]
        dl = dirs[xl]
        dr = dirs[xr]

        for p in possible:
            d = dirs[p]
            if (
                (xt == "." or d.n == dt.s)
                and (xr == "." or d.e == dr.w)
                and (xb == "." or d.s == db.n)
                and (xl == "." or d.w == dl.e)
            ):
                g[r][c] = p
                if not bad_loop(r, c):
                    if nxt(r, c):
                        return True

                g[r][c] = x

        return False

    c = dfs(0, 0)

    # s = "\n".join("".join(row) for row in g)
    # print(s)
    # input()

    print(get_cost(g))


sys.setrecursionlimit(1_000_000)
main()
