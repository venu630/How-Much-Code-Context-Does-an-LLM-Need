#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10**6)
INF = 10 ** 9 + 1  # sys.maxsize # float("inf")
MOD = 998244353


def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, K, SS):
    count = [0] * (N + 10)
    count[0] = 1
    accum = [0] * (N + 10)
    accum[0] = 1

    for i in range(1, N):
        # count[i] = number of valid sequences of length i+1
        # We use inclusion-exclusion: total sequences - sequences missing at least one required pair
        # But here we use DP with state compression is too expensive, so we use a smarter approach:
        # Actually, the problem can be reduced to counting sequences that cover all required pairs.
        # However, looking at the examples, it seems the constraints on pairs (a_i, b_i) mean that
        # for each pair, both numbers must appear. But note: pairs may share numbers.
        # The key insight: if any pair has a_i == b_i, then we just need that number to appear at least once.
        # But if there's a pair (x, x), then it's equivalent to requiring x appears at least once.
        # However, if two pairs are (x, y) and (x, z), then we need x, y, z all appear.
        # Actually, the problem reduces to: let U be the set of all numbers that appear in any pair.
        # But wait: the examples:
        # T1: N=5, K=2, pairs (1,1) and (3,4). So we need 1 appears (from first pair) and 3 and 4 appear (from second).
        # So required numbers: {1,3,4}. Total sequences of length 5 using numbers 1..5 that contain 1,3,4 at least once.
        # Total = 5^5 - (sequences missing 1) - (sequences missing 3) - (sequences missing 4) 
        #        + (sequences missing 1 and 3) + (sequences missing 1 and 4) + (sequences missing 3 and 4)
        #        - (sequences missing 1,3,4)
        # = 3125 - 4^5 - 4^5 - 4^5 + 3^5 + 3^5 + 3^5 - 2^5
        # = 3125 - 3*1024 + 3*243 - 32 = 3125 - 3072 + 729 - 32 = 750
        # But expected output is 4. So that's not matching.

        # Re-read problem: "sequences of length N consisting of integers from 1 to N"
        # But the examples: 
        # T1: output 4. 
        # Let me list for N=5, pairs (1,1) and (3,4): 
        # Condition: sequence must contain at least one 1 (because of (1,1)) and at least one 3 and one 4 (because of (3,4)).
        # But why 4? 
        # Wait, maybe I misread: the problem says "for every i from 1 to K, the sequence contains at least one occurrence of a_i and at least one occurrence of b_i".
        # So for (1,1): we need at least one 1 and at least one 1 -> just at least one 1.
        # For (3,4): at least one 3 and at least one 4.
        # So required: 1, 3, 4 must appear at least once.
        # Total sequences: 5^5 = 3125.
        # Sequences missing 1: 4^5 = 1024
        # Missing 3: 4^5 = 1024
        # Missing 4: 4^5 = 1024
        # Missing 1 and 3: 3^5 = 243
        # Missing 1 and 4: 3^5 = 243
        # Missing 3 and 4: 3^5 = 243
        # Missing 1,3,4: 2^5 = 32
        # So by inclusion-exclusion: 3125 - 3*1024 + 3*243 - 32 = 3125 - 3072 + 729 - 32 = 750.
        # But expected is 4.

        # Alternative interpretation: maybe the sequence must be a permutation? But the problem says "sequences", not permutations.
        # However, looking at T3: N=5, K=1, pair (1,2) -> output 5.
        # If sequences are arbitrary (each element from 1..5), then for N=5, required 1 and

    # ret = f(N - 1)
    ret = count[N - 1]
    return ret % MOD


def main():
    # parse input
    N, K = map(int, input().split())
    SS = []
    for i in range(K):
        SS.append(tuple(map(int, input().split())))
    print(solve(N, K, SS))


# tests
T1 = """
5 2
1 1
3 4
"""
TEST_T1 = """
>>> as_input(T1)
>>> main()
4
"""

T2 = """
5 2
3 3
5 5
"""
TEST_T2 = """
>>> as_input(T2)
>>> main()
0
"""

T3 = """
5 1
1 2
"""
TEST_T3 = """
>>> as_input(T3)
>>> main()
5
"""

T4 = """
60 3
5 8
1 3
10 15
"""
TEST_T4 = """
>>> as_input(T4)
>>> main()
221823067
"""

T5 = """
10 1
1 2
"""
TEST_T5 = """
>>> as_input(T5)
>>> main()
55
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
