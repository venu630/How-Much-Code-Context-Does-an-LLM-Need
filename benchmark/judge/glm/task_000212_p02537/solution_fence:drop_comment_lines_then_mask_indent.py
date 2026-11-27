#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10**6)
INF = 10 ** 9 + 1  # sys.maxsize # float("inf")
MOD = 10 ** 9 + 7


def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, K, AS):
    candidates = [[0]]
    for i in range(1, N):
        A = AS[i]
        new_candidates = []
        class FenwickTree:
            def __init__(self, size):
                self.n = size
                self.tree = [0] * (self.n + 1)

            def update(self, index, value):
                while index <= self.n:
                    if self.tree[index] < value:
                        self.tree[index] = value
                    else:
                        break
                    index += index & -index

            def query(self, index):
                res = 0
                while index > 0:
                    if self.tree[index] > res:
                        res = self.tree[index]
                    index -= index & -index
                return res

        max_val = 600000
        ft = FenwickTree(max_val + 1)




        A = AS[i]
        low = max(0, A - K)
        high = min(max_val, A + K)


        class SegmentTree:
            def __init__(self, data):
                self.n = len(data)
                self.size = 1
                while self.size < self.n:
                    self.size *= 2
                self.tree = [0] * (2 * self.size)
                for i in range(self.n):
                    self.tree[self.size + i] = data[i]
                for i in range(self.size - 1, 0, -1):
                    self.tree[i] = max(self.tree[2 * i], self.tree[2 * i + 1])

            def update(self, index, value):
                i = self.size + index
                self.tree[i] = value
                while i > 1:
                    i //= 2
                    self.tree[i] = max(self.tree[2 * i], self.tree[2 * i + 1])

            def query(self, l, r):
                res = 0
                l += self.size
                r += self.size
                while l < r:
                    if l % 2 == 1:
                        res = max(res, self.tree[l])
                        l += 1
                    if r % 2 == 1:
                        r -= 1
                        res = max(res, self.tree[r])
                    l //= 2
                    r //= 2
                return res
        candidates = new_candidates
        candidates.sort(key=len, reverse=True)
        # debug("candidates", candidates)
    return len(candidates[0])


def main():
    # parse input
    N, K = map(int, input().split())
    AS = []
    for i in range(N):
        AS.append(int(input()))

    print(solve(N, K, AS))


# tests
T1 = """
10 3
1
5
4
3
8
6
9
7
2
4
"""
TEST_T1 = """
>>> as_input(T1)
>>> main()
7
"""

T2 = """
6 2
5
7
3
3
3
3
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
