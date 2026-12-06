from math import sqrt
from collections import defaultdict, deque

with open("./input/day06.txt") as f:
    input = f.read()
input = input.strip()

rows = input.splitlines()

g = defaultdict(set)
for row in rows:
    k, vs = row.split("-")
    k = int(k)
    vs = map(int, vs.split(","))
    for v in vs:
        g[k].add(v)
        g[v].add(k)

corners = set()
for k, vs in g.items():
    if len(vs) == 2:
        corners.add(k)
        start = k

size = round(sqrt(len(g.keys())))


def bfs(start):
    dist = {start: 0}
    q = deque([start])

    while q:
        k = q.popleft()
        for n in g[k]:
            if n not in dist:
                dist[n] = dist[k] + 1
                q.append(n)
    return dist


dists = [bfs(c) for c in corners]

for node in g:
    if len({d[node] for d in dists}) == 1:
        print(node)

corners = [x for x in corners]
A = corners[0]
dist_A = bfs(A)
B = [c for c in corners if dist_A[c] == size - 1][0]
dist_B = bfs(B)

pos = {
    k: (
        (dist_A[k] + dist_B[k] - (size - 1)) // 2,
        (dist_A[k] - dist_B[k] + (size - 1)) // 2,
    )
    for k in g
}

import numpy as np

P = np.array([pos[1], pos[2], pos[3]]).T
T = np.array([(47, 30), (29, 59), (56, 35)]).T
# T = np.array([(11, 20), (10, 22), (12, 20)]).T

V = np.vstack([P, np.ones(3)])
W = np.vstack([T, np.ones(3)])
M = W @ np.linalg.inv(V)

r, c = pos[2026]
print(M @ np.array([r, c, 1]))

# 1: 1,0 -> 11,20
# 2: 0,2 -> 10,22
# 3: 2,0 -> 12,20
# 7: 2,2 -> 12,22
#
# V = 1 0 2
#     0 2 0
#     1 1 1
#
# W = 11 10 12
#     20 22 20
#     1  1  1
