"""Find one-move matchstick equations (7-segment digits) and every valid solution, so a puzzle has exactly one answer.

Usage:  python tools/matchstick_solver.py            -> equations with exactly one solution
        python tools/matchstick_solver.py 6+4=4      -> every solution of one equation
"""
import itertools
import sys

# segments: a top, b top-right, c bottom-right, d bottom, e bottom-left, f top-left, g middle
DIG = {0: "abcdef", 1: "bc", 2: "abged", 3: "abgcd", 4: "fgbc", 5: "afgcd", 6: "afgedc", 7: "abc", 8: "abcdefg",
       9: "abcdfg"}
SEGS = {frozenset(v): k for k, v in DIG.items()}
OPS = {frozenset("h"): "-", frozenset("hv"): "+"}


def cells(eq):
    a, op, b, c = eq
    return [frozenset(DIG[a]), frozenset("h" if op == "-" else "hv"), frozenset(DIG[b]), frozenset(DIG[c])]


def read(cs):
    a, op, b, c = SEGS.get(cs[0]), OPS.get(cs[1]), SEGS.get(cs[2]), SEGS.get(cs[3])
    return None if None in (a, op, b, c) else (a, op, b, c)


def true(eq):
    a, op, b, c = eq
    return (a + b if op == "+" else a - b) == c


def solve(eq):
    cs, out = cells(eq), {}
    slots = [(i, s) for i in range(4) for s in ("hv" if i == 1 else "abcdefg")]
    for i, s in slots:
        if s not in cs[i]:
            continue
        for j, r in slots:
            if r in cs[j] or (i, s) == (j, r):
                continue
            n = list(cs)
            n[i] = n[i] - {s}
            n[j] = n[j] | {r}
            e = read(n)
            if e and true(e):
                out[e] = ((i, s), (j, r))
    return out


if __name__ == "__main__":
    if len(sys.argv) > 1:
        q = sys.argv[1]
        print(solve((int(q[0]), q[1], int(q[2]), int(q[4]))))
        sys.exit()
    for a, op, b, c in itertools.product(range(10), "+-", range(10), range(10)):
        if not true((a, op, b, c)):
            s = solve((a, op, b, c))
            if len(s) == 1:
                (e, mv), = s.items()
                print(f"{a}{op}{b}={c}  ->  {e[0]}{e[1]}{e[2]}={e[3]}  {mv}")
