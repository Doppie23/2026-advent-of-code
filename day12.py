import heapq
from collections import deque
from functools import cache

with open("./input/day12.txt") as f:
    input = f.read()

dirs = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}

rec = {}
mun = {}

n = 0
for chunk in input.split('Room "')[1:]:
    name, *lines = chunk.split()
    n = len(lines[0])
    rec[name[0]] = lines[:n]
    mun[name[0]] = lines[n:]


def door(d):
    center = n // 2
    return {
        "L": (center, 0),
        "R": (center, n - 1),
        "U": (0, center),
        "D": (n - 1, center),
    }[d]


@cache
def go(room, depth, entry):
    if depth == 0:
        bfs(room, entry)
    return dijkstra(room, depth, entry)


def bfs(room, entry):
    grid = mun[room]
    start = door(entry)
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for dr, dc in dirs.values():
            a, b = r + dr, c + dc
            if 0 <= a < n and 0 <= b < n and grid[a][b] == "." and (a, b) not in dist:
                dist[a, b] = dist[r, c] + 1
                q.append((a, b))
    return {e: dist[door(e)] for e in dirs if e != entry and door(e) in dist}


def dijkstra(room, depth, entry):
    grid = rec[room]

    opp_dir = {"L": "R", "R": "L", "U": "D", "D": "U"}

    seen = set()
    out = {}

    pq = [(0, *door(entry), entry)]

    while pq:
        cost, r, c, d = heapq.heappop(pq)

        if (r, c, d) in seen:
            continue
        seen.add((r, c, d))

        for e, steps in go(grid[r][c], depth - 1, d).items():
            dr, dc = dirs[e]
            nr, nc = r + dr, c + dc

            if 0 <= nr < n and 0 <= nc < n:
                heapq.heappush(pq, (cost + steps + 1, nr, nc, opp_dir[e]))
            elif (r, c) == door(e):
                out[e] = min(out.get(e, 999999999999999999), cost + steps)

    out.pop(entry, None)
    return out


print(go("T", 9, "L")["R"])
