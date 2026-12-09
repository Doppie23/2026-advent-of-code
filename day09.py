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

    follow = {
        "|": [(1, 0), (-1, 0)],
        "-": [(0, 1), (0, -1)],
        "F": [(0, 1), (1, 0)],
        "7": [(0, -1), (1, 0)],
        "L": [(-1, 0), (0, 1)],
        "J": [(-1, 0), (0, -1)],
    }

    possible = ["|", "-", "F", "7", "L", "J"]

    def fit(r, c) -> list[str]:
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
        return found

    for part in range(1, 3):
        made_change = True
        while made_change:
            made_change = False
            for r, row in enumerate(g):
                for c, x in enumerate(row):
                    if x != ".":
                        continue
                    ps = fit(r, c)
                    # if new == None:
                    #     continue
                    if len(ps) == 0:
                        continue
                    if len(ps) == 1:
                        g[r][c] = ps[0]
                        made_change = True
                    elif part == 2:
                        found = []
                        for p in ps:
                            g[r][c] = p
                            fs = follow[p]
                            start = [
                                (r + dr, c + dc)
                                for dr, dc in fs
                                if g[r + dr][c + dc] != "."
                            ]
                            if len(start) == 0:
                                break

                            nr, nc = start[0]
                            came = (r, c)

                            while True:
                                # print(g[nr][nc])
                                fs = follow[g[nr][nc]]
                                nnr, nnc = next(
                                    (nr + dr, nc + dc)
                                    for dr, dc in fs
                                    if (nr + dr, nc + dc) != came
                                )
                                came = (nr, nc)
                                nr, nc = nnr, nnc

                                if g[nr][nc] == ".":
                                    if (r - nr == 0 and abs(c - nc) <= 1) or (
                                        c - nc == 0 and abs(r - nr) <= 1
                                    ):
                                        # can we reach this with the current connection?

                                        pfs = follow[p]
                                        can_reach = False
                                        for dr, dc in pfs:
                                            if (r + dr, c + dc) == (nr, nc):
                                                can_reach = True
                                        if can_reach:
                                            # not valid, would create loop
                                            g[r][c] = "."
                                        else:
                                            found.append(p)
                                    else:
                                        found.append(p)
                                    break

                        if len(found) == 1:
                            g[r][c] = found[0]
                            made_change = True
                        else:
                            g[r][c] = "."

                # s = "\n".join("".join(row) for row in g)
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

    # conn = {"|": "NS", "-": "EW", "F": "ES", "7": "SW", "L": "NE", "J": "NW"}
    # step = {"N": (-1, 0), "S": (1, 0), "E": (0, 1), "W": (0, -1)}
    # opp = {"N": "S", "S": "N", "E": "W", "W": "E"}
    # total = sum(x != "#" for row in g for x in row)
    #
    # def bad_loop(r, c):
    #     pos, came, n = (r, c), None, 0
    #     while True:
    #         t = g[pos[0]][pos[1]]
    #         if t == ".":
    #             return False
    #
    #         d = next(d for d in conn[t] if d != came)
    #
    #         pos = (pos[0] + step[d][0], pos[1] + step[d][1])
    #         came = opp[d]
    #         n += 1
    #         if pos == (r, c):
    #             return n < total
    #
    # def nxt(r, c):
    #     if c + 1 < len(g[r]):
    #         return dfs(r, c + 1)
    #     if r + 1 <= len(g):
    #         return dfs(r + 1, 0)
    #     return True
    #
    # def dfs(r, c) -> bool:
    #     if r == len(g):
    #         return True
    #
    #     x = g[r][c]
    #     if x != ".":
    #         return nxt(r, c)
    #
    #     # s = "\n".join("".join(row) for row in g)
    #     # print(s)
    #     # input()
    #
    #     xt = g[r - 1][c] if r - 1 >= 0 else "-"
    #     xb = g[r + 1][c] if r + 1 < len(g) else "-"
    #     xl = g[r][c - 1] if c - 1 >= 0 else "|"
    #     xr = g[r][c + 1] if c + 1 < len(g[r]) else "|"
    #
    #     dt = dirs[xt]
    #     db = dirs[xb]
    #     dl = dirs[xl]
    #     dr = dirs[xr]
    #
    #     for p in possible:
    #         d = dirs[p]
    #         if (
    #             (xt == "." or d.n == dt.s)
    #             and (xr == "." or d.e == dr.w)
    #             and (xb == "." or d.s == db.n)
    #             and (xl == "." or d.w == dl.e)
    #         ):
    #             g[r][c] = p
    #             if not bad_loop(r, c):
    #                 if nxt(r, c):
    #                     return True
    #
    #             g[r][c] = x
    #
    #     return False
    #
    # c = dfs(0, 0)
    #
    # # s = "\n".join("".join(row) for row in g)
    # # print(s)
    # # input()
    #
    # print(get_cost(g))


sys.setrecursionlimit(1_000_000)
main()
