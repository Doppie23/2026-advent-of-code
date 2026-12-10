from collections import deque
from heapq import heappop, heappush

with open("./input/day10.txt") as f:
    grids = f.read().strip().split("\n\n")

grids = [g.splitlines() for g in grids]

p1 = 1
p2 = 1

for g in grids:
    h = [[0 for _ in rows] for rows in g]

    s_locs = []
    a_locs = []
    height = len(h)
    width = len(h[0])

    for r in range(height):
        for c in range(width):
            if g[r][c] == "S":
                s_locs.append((r, c))
            if g[r][c] == "@":
                a_locs.append((r, c))

    for s in s_locs:
        q = deque([(0, s)])
        seen = set()

        while q:
            steps, (r, c) = q.popleft()
            if g[r][c] == "#":
                continue
            if (r, c) in seen:
                continue
            seen.add((r, c))

            h[r][c] = steps

            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                q.append((steps + 1, (r + dr, c + dc)))

    p1 *= sum(h[r][c] for r, c in a_locs)

    q = []
    heappush(q, (0, 0, tuple(a for a in a_locs)))
    seen = set()

    while len(q) > 0:
        _, steps, ps = heappop(q)
        if all(g[r][c] == "S" for r, c in ps):
            p2 *= steps
            break
        if ps in seen:
            continue
        seen.add(ps)

        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            new_pos = []
            max_h = 0
            for r, c in ps:
                nr, nc = r + dr, c + dc

                if g[nr][nc] == "#":
                    nr, nc = r, c

                max_h = max(max_h, h[nr][nc])
                new_pos.append((nr, nc))

            f = (steps + 1) + max_h
            heappush(q, (f, steps + 1, tuple(new_pos)))


print(p1)
print(p2)
