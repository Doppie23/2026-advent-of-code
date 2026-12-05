from collections import deque


def moves(x):
    s = str(x)

    yield int(s + "5")
    yield int(s + "9")
    yield x * 7
    yield x * 6
    yield int(s.replace("1", "9"))
    yield int(s.replace("0", "8"))
    yield int(oct(x)[2:])
    yield x // 2
    yield int(s[:-1]) if len(s) > 1 else 0


res = set()


def dfs(x, depth):
    global res

    if depth == 4:
        return

    for n in moves(x):
        res.add(n)
        dfs(n, depth + 1)


dfs(0, depth=1)

print(sum(res))


def bfs():
    seen = {0}
    q = deque([0])

    while q:
        x = q.popleft()
        for n in moves(x):
            if len(str(n)) > 4:
                continue
            if n not in seen:
                seen.add(n)
                q.append(n)

    return sum(seen)


print(bfs())
