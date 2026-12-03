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


def get(r, c):
    if r >= len(rows) or r < 0:
        return "."
    row = rows[r]
    if c >= len(row) or c < 0:
        return "."
    # print("Get: ", r, c, row[c])
    return row[c]


def debug(coords):
    board = [["." for _ in row] for row in input.splitlines()]
    for r, c in coords:
        print(f"({r},{c})")
        board[r][c] = "#"

    print("\n".join("".join(row) for row in board))


p2 = 0
for r, row in enumerate(rows):
    for c, x in enumerate(row):
        if x == ".":
            continue
        for l in range(1, len(row)):
            for dr in range(min(l, len(rows) - r)):
                dc = l - dr
                # get(r + dr, c + dc)
                if (
                    get(r + dr, c + dc) == "#"
                    and get(r + dr + dc, c + dc - dr) == "#"
                    and get(r + dc, c - dr) == "#"
                ):
                    # debug(
                    #     [
                    #         (r, c),
                    #         (r + dr, c + dc),
                    #         (r + dr + dc, c + dc - dr),
                    #         (r + dc, c - dr),
                    #     ]
                    # )
                    p2 += 1


print(p2)
