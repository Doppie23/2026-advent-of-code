with open("./input/day04.txt") as f:
    input = f.read()
input = input.strip()

rows = input.splitlines()


def go(r):
    for size in range(1, len(r)):
        valid = True
        for col in range(0, size):
            x = "?"
            i = col
            while i < len(r):
                c = r[i]
                if c != "?" and x != "?" and c != x:
                    valid = False
                    break
                if c != "?":
                    x = c
                i += size
            if not valid:
                break
        if valid:
            return size
    return len(r)


p1 = 0
for r in rows:
    p1 += go(r)
print(p1)

print(go("".join(rows)))
