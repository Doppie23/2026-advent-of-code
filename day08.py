import functools
from math import isqrt

# abcde
#
# abcde a
#       5+1: 1
#       +1, so falls in part with len 1
#
# abcde a      | c          b
#       5+1: 1 | 5+2: (2+1) 5+3: (2)
#
# abcde a      | c            b
#       5+1: 1 | 5+2: (2 + 1) 5+3: (2)
#
# abcde a      | c            b        | e            d            c
#       5+1: 1 | 5+2: (2 + 1) 5+3: (2) | 5+4: (3 + 2) 5+5: (3 + 1) 5+6 (3)
#
# abcde acb | e            d            c       | c
#           | 5+4: (3 + 2) 5+5: (3 + 1) 5+6 (3) | 5+7: (4 + 3)
#
# 1: 1-1
# 2: 2-3
# 3: 4-6
# 4: 7-10
# 5: 11-15
# 6: (1+2+3+4+5 +1) - x+5
# 6: (n(n+1)/2 +1) for n = 5 - x+5


with open("./input/day08.txt") as f:
    rows = f.read().strip().splitlines()

s = rows[0].split(": ")[1]
pass_start = int(rows[1].split(": ")[1])
pass_len = int(rows[2].split(": ")[1])


@functools.cache
def char_at(idx):
    n = len(s)
    if idx - 1 < n:
        return s[idx - 1]

    i = idx - n
    x = (1 + isqrt(8 * i - 7)) // 2

    a = x - 1
    rem = i - (a * (a + 1)) // 2

    real_idx = x + x - rem
    if real_idx - 1 < n:
        return s[real_idx - 1]
    return char_at(real_idx)


p1 = ""
for i in range(pass_start, pass_start + pass_len):
    p1 += char_at(i)

print(p1)


pass_start += 100000000000000
p2 = ""
for i in range(pass_start, pass_start + pass_len):
    p2 += char_at(i)

print(p2)
