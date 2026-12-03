with open("./input/day03.txt") as f:
    input = f.read()
input = input.strip()

rows = [[c for c in row] for row in input.splitlines()]


p1 = 0
for r, row in enumerate(rows):
    for c, x in enumerate(row):
        if x == ".":
            continue
        for l in range(1, min(len(row) - c, len(rows) - r)):
            if row[c + l] == ".":
                continue
            if rows[r + l][c] == "#" and rows[r + l][c + l] == "#":
                p1 += 1

print(p1)


points = {(r, c) for r, row in enumerate(rows) for c, x in enumerate(row) if x == "#"}


def debug(coords):
    board = [["." for _ in row] for row in input.splitlines()]
    for r, c in coords:
        print(f"({r},{c})")
        board[r][c] = "#"

    print("\n".join("".join(row) for row in board))


p2 = 0

s_points = sorted(points)

for i, (r1, c1) in enumerate(s_points):
    for r2, c2 in s_points[i + 1 :]:
        dr = r2 - r1
        if dr > c1:
            break

        dc = c2 - c1
        if dc <= 0:
            continue

        if (r1 + dc, c1 - dr) in points and (r2 + dc, c2 - dr) in points:
            p2 += 1


print(p2)
