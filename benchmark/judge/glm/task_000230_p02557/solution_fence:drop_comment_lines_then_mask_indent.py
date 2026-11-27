#!/usr/bin/env python3
from heapq import heappush, heappop
import sys
sys.setrecursionlimit(10**6)
INF = 10 ** 9 + 1  # sys.maxsize # float("inf")
MOD = 10 ** 9 + 7


def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, AS, BS):
    acount = [0] * (N + 10)
    bcount = [0] * (N + 10)
    for i in range(N):
        acount[AS[i]] += 1
        bcount[BS[i]] += 1

    overlap = []
    queue = []
    for i in range(N + 10):
        if acount[i] + bcount[i] > N:
            print("No")
            return
        if acount[i] and bcount[i]:
            overlap.append(i)
        if bcount[i]:
            heappush(queue, (- acount[i] - bcount[i], i))

    debug("queue", queue)
    ret = []
    for i in range(N):
        cx, x = heappop(queue)
        temp = []
        found = False
        while queue:
            cx, x = heappop(queue)
            if x != AS[i]:
                ret.append(x)
                new_cx = cx + 1
                if new_cx < 0:
                    heappush(queue, (new_cx, x))
                found = True
                break
            else:
                temp.append((cx, x))

        if not found:
            total_overlap = 0
            for v in range(N + 10):
                total_overlap += min(acount[v], bcount[v])
            if total_overlap == N:
                print("No")
                return

            for item in temp:
                heappush(queue, item)
            if not queue:
                print("No")
                return
            cx, x = heappop(queue)
            if x == AS[i]:
                print("No")
                return
            ret.append(x)
            new_cx = cx + 1
            if new_cx < 0:
                heappush(queue, (new_cx, x))
            for item in temp:
                heappush(queue, item)

    print("Yes")
    print(*ret, sep=" ")


def main():
    # parse input
    N = int(input())
    AS = list(map(int, input().split()))
    BS = list(map(int, input().split()))
    solve(N, AS, BS)


# tests
T01 = """
2
1 1
1 1
"""
TEST_T01 = """
>>> as_input(T01)
>>> main()
No
"""

T02 = """
2
1 1
1 2
"""
TEST_T02 = """
>>> as_input(T02)
>>> main()
No
"""

T03 = """
2
1 3
2 3
"""
TEST_T03 = """
>>> as_input(T03)
>>> main()
3 2
"""

T04 = """
2
1 2
1 3
"""
TEST_T04 = """
>>> as_input(T04)
>>> main()
3 1
"""

T1 = """
6
1 1 1 2 2 3
1 1 1 2 2 3
"""
TEST_T1 = """
>>> as_input(T1)
>>> main()
2 2 3 1 1 1
"""


def _test():
    import doctest
    doctest.testmod()
    g = globals()
    for k in sorted(g):
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k], g, name=k)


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
