#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10**6)
INF = 10 ** 9 + 1  # sys.maxsize # float("inf")
MOD = 10 ** 9 + 7


def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, SS):
    from collections import defaultdict
    SS.sort(key=lambda s: -len(s))
    debug(": SS", SS)
    ret = 0
    table = defaultdict(lambda: defaultdict(set))
    shortest = INF
    for i, s in enumerate(SS):
        l = len(s)
        if shortest == INF:
            shortest = l
            table[l][s] = set([i])
        elif shortest == l:
            ret += len(table[l][s])
            table[l][s].add(i)

        elif shortest > l:
            # progress DP
            # progress DP
            for l2 in range(shortest, l):
                for key in list(table[l2].keys()):
                    if key.startswith(s):
                        ret += len(table[l2][key])
                        table[l2][key].add(i)
                        # remove the key to avoid double counting in future iterations
                        del table[l2][key]
            ret += len(table[l][s])
            table[l][s].add(i)
            ret += len(table[l][s])
            table[l][s].add(i)

        else:
            raise NotImplementedError

    return ret


def main():
    # parse input
    N = int(input())
    SS = []
    for i in range(N):
        SS.append(input().strip().decode('ascii'))
    print(solve(N, SS))


def f(s):
    from collections import deque
    q = deque([s])
    while q:
        x = q.popleft()
        if len(x) > 1:
            q.append(x[0] + x[2:])
            q.append(x[1:])
        print(x)


# tests
T1 = """
3
abcxyx
cyx
abc
"""
TEST_T1 = """
>>> as_input(T1)
>>> main()
1
"""

T2 = """
6
b
a
abc
c
d
ab
"""
TEST_T2 = """
>>> as_input(T2)
>>> main()
5
"""


def _test():
    import doctest
    doctest.testmod()
    g = globals()
    for k in sorted(g):
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k], g)


def as_input(s):
    "use in test, use given string as input file"
    import io
    f = io.StringIO(s.strip())
    g = globals()
    g["input"] = lambda: bytes(f.readline(), "ascii")
    g["read"] = lambda: bytes(f.read(), "ascii")


input = sys.stdin.buffer.readline
read = sys.stdin.buffer.read

if sys.argv[-1] == "-t":
    print("testing")
    _test()
    sys.exit()

main()
