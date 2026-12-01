from collections import Counter

with open("./input/day01.txt") as f:
    input = f.read()

nums = [int(x) for x in input.splitlines()]

c = Counter(nums)

s = [k for k, _ in sorted(c.items(), key=lambda x: -x[1])]
p1 = 1
for x in s[:3]:
    p1 *= x

p2 = 1
for x in s[-3:]:
    p2 *= x

print(p1)
print(p2)
