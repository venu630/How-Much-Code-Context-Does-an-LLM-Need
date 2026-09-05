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
        if cx + N < 0:
            # This element is still available (since cx is negative of remaining count)
            # But we need to ensure we don't exceed the total count
            # Actually, cx = -(acount[x] + bcount[x]) initially, and we decrement as we use
            # But the code doesn't track remaining counts properly in the queue
            # Let's reconsider: the queue stores (-total_count, value) but we need to track remaining
            # The current approach is flawed. Let's look at the problem differently.
            # Actually, the correct approach is:
            # We need to construct a sequence of length N that is a permutation of the multiset union.
            # The multiset union has size 2N, but we need a sequence of length N.
            # Wait, this doesn't make sense. Let me re-read the problem.
            # "construct a third sequence of the same length such that the third sequence is a permutation of the multiset union"
            # But the multiset union of two sequences of length N has size 2N, so a sequence of length N cannot be a permutation of it.
            # There must be a misunderstanding.
            # Looking at the test cases:
            # T01: N=2, AS=[1,1], BS=[1,1] -> multiset union = {1,1,1,1} (size 4), but output is "No"
            # T03: N=2, AS=[1,3], BS=[2,3] -> multiset union = {1,2,3,3} (size 4), output is "3 2" (size 2)
            # This suggests the problem is actually: construct a sequence of length N that contains exactly one copy of each element that appears in both sequences? No.
            # Let me re-read: "permutation of the multiset union" - but that would require length 2N.
            # Wait, the problem statement might be wrong, or I'm misreading.
            # Looking at T03: input [1,3] and [2,3], output "3 2". The multiset union is {1,2,3,3}. 
            # "3 2" is not a permutation of that.
            # Alternative interpretation: maybe it's asking for a sequence that is a permutation of the intersection? No, intersection is {3}.
            # Let me check the sample outputs again:
            # T03: AS=[1,3], BS=[2,3] -> output "3 2"
            # T04: AS=[1,2], BS=[1,3] -> output "3 1"
            # T1: AS=[1,1,1,2,2,3], BS=[1,1,1,2,2,3] -> output "2 2 3 1 1 1"
            # In T1, the output has the same elements as the input sequences (each element appears 3 times in AS and 3 times in BS, output has 3 copies of each).
            # Wait, no: AS has three 1s, two 2s, one 3; BS same. Output has one 2, one 2, one 3, three 1s? No: "2 2 3 1 1 1" has two 2s, one 3, three 1s.
            # That's 2+1+3=6 elements, which matches N=6.
            # So the output sequence has length N, and it's a permutation of... what?
            # The multiset union would have 12 elements, but output has 6.
            # Another interpretation: maybe it's asking for a sequence that is a permutation of one of the sequences? But T03 output "3 2" is not a permutation of [1,3] or [2,3].
            # Let me think differently. Maybe the problem is: construct a sequence C of length N such that for each element x, the number of times x appears in C is at most the number of times it appears in A plus the number of times it appears in B, and the total is N. But that's always possible if the total count is at least N, which it is (2N).
            # But T01 and T02 output "No", so there must be additional constraints.
            # Looking at T01: AS=[1,1], BS=[1,1]. Total count of 1 is 4. We need to pick N=2 elements. Why "No"?
            # T02: AS=[1,1], BS=[1,2]. Total counts: 1->3, 2->1. We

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
