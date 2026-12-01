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
        # We need to assign a value from B to the current position in A (which is AS[i])
        # such that the value is not equal to AS[i].
        # We are using a max-heap (by negative counts) to prioritize values that have the most remaining occurrences.
        # We pop the most frequent value first. If it is the same as AS[i], we try the next one.
        # If there's no other value, then it's impossible (but we already checked the total counts per value, so this should not happen if the initial check passed).
        # However, we must push back the popped value if we don't use it.

        # We need to pop until we find a value that is not AS[i]
        # But we must remember the popped ones to push back.
        temp = []
        found = False
        while queue:
            cx, x = heappop(queue)
            if x != AS[i]:
                # Use this value
                ret.append(x)
                # Update the count: cx is negative, so we add 1 (which means subtract 1 from the absolute count)
                new_cx = cx + 1
                if new_cx < 0:
                    heappush(queue, (new_cx, x))
                found = True
                break
            else:
                # This value is the same as AS[i], so we cannot use it here.
                # Save it for later.
                temp.append((cx, x))

        if not found:
            # This means all remaining values in the heap are equal to AS[i].
            # This should not happen if the initial check (acount[i] + bcount[i] <= N) holds.
            # However, it can happen if the distribution is such that we are forced into a corner.
            # For example, if A = [1, 1, 2] and B = [1, 1, 2]. The initial check passes (1:2, 2:1 -> 3<=3).
            # But when i=0, we pick 2. When i=1, we pick 1. When i=2, we have only 1 left, which is equal to A[2]=2.
            # So the initial check is necessary but not sufficient. We need a more robust check.
            # The problem is that we are processing A in sorted order, which might force a conflict.
            # A better approach is to rotate B by some amount.
            # Let's try a different approach: find a rotation of B that works.
            # The condition is that for all i, A[i] != B[(i+k) mod N] for some k.
            # This is equivalent to the maximum overlap between A and a rotated B being less than N.
            # The maximum overlap is max_k sum_i [A[i] == B[(i+k) mod N]].
            # We can compute this with convolution or by checking for each value v, the number of times A and B have v.
            # The maximum overlap is sum_v min(acount[v], bcount[v]).
            # If this sum is N, then it's impossible. Otherwise, it's possible.
            # Let's check this condition first.
            total_overlap = 0
            for v in range(N + 10):
                total_overlap += min(acount[v], bcount[v])
            if total_overlap == N:
                print("No")
                return

            # If we are here, it means the greedy heap approach failed, but a solution exists.
            # We need to implement a different strategy.
            # Let's try to find a rotation k such that A[i] != B[(i+k) % N] for all i.
            # We can find the smallest k such that B[k] != A[0].
            # Then, we can try to rotate B by k.
            # But this might not work for all i.
            # A known solution for this problem is to find a rotation where the maximum number of matches is minimized.
            # The rotation that minimizes the number of matches is the one we want.
            # We can find the rotation k that minimizes the number of i where A[i] == B[(i+k) % N].
            # The minimum number of matches is total_overlap - max_shift_overlap.
            # This is getting complicated. Let's stick to the heap approach but fix the bug.
            # The bug is that we are not pushing back the temp values if we don't find a suitable one.
            # But in the case where we don't find one, we should return "No".
            # However, the initial check (acount[i] + bcount[i] <= N) is not sufficient.
            # The correct necessary and sufficient condition is that for every value v, the number of times v appears in A and B is not too large.
            # Specifically, for every value v, the number of times v appears in A plus the number of times v appears in B must be <= N.
            # This is the check we did at the beginning. If it passes, a solution exists.
            # So the heap approach should always find a solution if the initial check passes.
            # The problem in the sample input 3 is that the heap approach might get stuck.
            # Let's re-examine the heap approach.
            # We are processing A in sorted order. This might be the problem.
            # We should process A in an order that avoids conflicts.
            # Let's try to process A in the order of the values that have the most conflicts.
            # This is similar to the problem of derangements with multisets.
            # A known strategy is to assign the most frequent values in B to the positions in A where they are not equal.
            # We can try to sort A in descending order of the frequency of its elements.
            # But A is given sorted. We can't change the order of A.
            # The problem requires that for each i, A[i] != B[i] after reordering B.
            # So the order of A is fixed.
            # The heap approach is the right idea, but we need to be more careful.
            # Let's try to find the value in B with the highest remaining count that is not equal to A[i].
            # If there are multiple, we can choose any.
            # If there is only one value left and it is equal to A[i], then it's impossible.
            # But the initial check should prevent this.
            # Let's try to implement the heap approach correctly.
            # We need to push back the temp values if we don't use them.
            for item in temp:
                heappush(queue, item)
            # Now, try again. But if the queue is empty, then it's impossible.
            if not queue:
                print("No")
                return
            cx, x = heappop(queue)
            if x == AS[i]:
                # This should not happen if the initial check passed.
                print("No")
                return
            ret.append(x)
            new_cx = cx + 1
            if new_cx < 0:
                heappush(queue, (new_cx, x))
            # Push back the temp values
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
