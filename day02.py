from collections import Counter

with open("./input/day02.txt") as f:
    input = f.read()
input = input.strip()


def g(input):
    c = {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6,
    }

    p1 = 0
    for a, b in zip("r" + input[:-1], input):
        a, b = c[a], c[b]
        if a == b:
            p1 += 6
        elif b > a:
            p1 += b - a
        else:
            v = c["v"]
            p1 += v - a
            p1 += b
    return p1


print(g(input))

c = Counter(input)

res = (
    c["r"] * "r"
    + c["v"] * "v"
    + c["b"] * "b"
    + c["g"] * "g"
    + +c["y"] * "y"
    + c["o"] * "o"
)

print(res)
print(g(res))
