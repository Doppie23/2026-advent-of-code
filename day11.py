from dataclasses import dataclass
import re

with open("./input/day11.txt") as f:
    input = f.read().strip().splitlines()


@dataclass
class Add:
    value: int


@dataclass
class Sub:
    value: int


@dataclass
class Lt:
    value: int


@dataclass
class Gt:
    value: int


@dataclass
class Inst:
    op: Add | Sub
    constraint: Lt | Gt | None = None


insts: list[Inst] = []

for row in input:
    # i = Inst()

    opp: Add | Sub | None = None
    add = re.match(r"acc = acc \+ (-?\d+).*", row)

    if add is not None:
        (d,) = add.groups()
        opp = Add(int(d))
    sub = re.match(r"acc = (-?\d+) - acc.*", row)
    if sub is not None:
        (d,) = sub.groups()
        opp = Sub(int(d))

    constraint = None
    const_match = re.match(r".+ if acc ([<>]) (-?\d+)", row)

    if const_match is not None:
        s, d = const_match.groups()
        if s == "<":
            constraint = Lt(int(d))
        if s == ">":
            constraint = Gt(int(d))

    assert opp is not None
    insts.append(Inst(opp, constraint))


def run(acc):
    for i in insts:
        match i.constraint:
            case Lt(value=d):
                if acc >= d:
                    continue
            case Gt(value=d):
                if acc <= d:
                    continue
            case None:
                ...

        match i.op:
            case Add(value=d):
                acc += d
            case Sub(value=d):
                acc = d - acc
    return acc


print(run(2026))


from math import inf


def merge(ivs):
    ivs.sort()
    out = []
    for a, b in ivs:
        if out and a <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def clip(ivs, domain):
    lo, hi = domain
    return [(max(a, lo), min(b, hi)) for a, b in ivs if max(a, lo) <= min(b, hi)]


def backwards(target):
    S = [(target, target)]

    for inst in reversed(insts):
        match inst.constraint:
            case Lt(value=d):
                yes, no = (-inf, d - 1), (d, inf)
            case Gt(value=d):
                yes, no = (d + 1, inf), (-inf, d)
            case None:
                yes, no = (-inf, inf), None

        match inst.op:
            case Add(value=d):
                pre = [(a - d, b - d) for a, b in S]
            case Sub(value=d):
                pre = [(d - b, d - a) for a, b in S]

        nxt = clip(pre, yes)

        if no is not None:
            nxt += clip(S, no)
        S = merge(nxt)
    return S


print(sum(b - a + 1 for a, b in backwards(2026)))
