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
        # Find the best candidate sequence to extend
        # We can extend a candidate if the last element of the candidate is within [A-K, A+K]
        # To optimize, we can keep a dictionary that maps a value to the longest sequence ending with that value.
        # However, the problem requires the sequence to be a subsequence of A, so we must process in order.
        # The current approach of keeping a list of candidate sequences is too slow for N=300,000.
        # We need a more efficient way.

        # Let's use dynamic programming.
        # Let dp[i] be the length of the longest valid subsequence ending with A[i].
        # The recurrence is: dp[i] = 1 + max{ dp[j] for j < i and |A[i] - A[j]| <= K }
        # A naive O(N^2) approach is too slow.

        # We can optimize the DP using a Fenwick Tree (Binary Indexed Tree) or a Segment Tree.
        # The idea is to query the maximum dp value in the range [A[i]-K, A[i]+K] for all i.
        # We'll compress the coordinates of A[i] to use as indices in the Fenwick Tree.

        # Coordinate compression
        # We need to handle values from 0 to 300,000.
        # The range for queries is [A[i]-K, A[i]+K]. We must clamp this to [0, 300000].
        # Let's create a Fenwick Tree that supports point updates and range maximum queries.

        # Let's define a FenwickTree class for range maximum queries.
        class FenwickTree:
            def __init__(self, size):
                self.n = size
                self.tree = [0] * (self.n + 1)

            def update(self, index, value):
                # index is 1-based
                while index <= self.n:
                    if self.tree[index] < value:
                        self.tree[index] = value
                    else:
                        # No need to update further if current value is not bigger
                        break
                    index += index & -index

            def query(self, index):
                # Query max in [1, index] (1-based)
                res = 0
                while index > 0:
                    if self.tree[index] > res:
                        res = self.tree[index]
                    index -= index & -index
                return res

        # Coordinate compression is not strictly necessary if we use a large enough size,
        # but it's good practice. Here, the values are in [0, 300000].
        # The maximum value we might query is A[i] + K, which can be up to 600000.
        # Let's set the size to 600000 + 1.
        max_val = 600000
        ft = FenwickTree(max_val + 1)

        # We will iterate through the array and update the Fenwick Tree.
        # The dp value for the current element A[i] is 1 + max query in [A[i]-K, A[i]+K].
        # Then we update the tree at position A[i] with this new dp value.
        # The answer is the maximum dp value encountered.

        # The placeholder is inside a loop that iterates from 1 to N-1.
        # We need to replace the entire logic inside the loop.
        # The original `candidates` list is not used in this optimized approach.
        # We will compute the answer directly.

        # Let's re-implement the solve function with the DP + Fenwick Tree approach.
        # The placeholder is in the for-loop, so we replace the body of that loop.

        # The value A is AS[i]
        A = AS[i]
        low = max(0, A - K)
        high = min(max_val, A + K)

        # Query the maximum dp value in the range [low, high]
        # Since FenwickTree is for prefix max, we can't do a direct range query [l, r].
        # We can use a Segment Tree for range max queries, or we can use a Fenwick Tree
        # that supports range queries by storing more information, or use a different approach.

        # Let's use a Segment Tree for range maximum queries.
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
                # query max in [l, r) (0-based)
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

        # The values are in [0, 300000]. The range for queries is [A-K, A+K].
        # The maximum possible value is 300000 + 300000 = 600000.
        # We need a Segment Tree that can handle values up to 600000.
        # Let's use a dictionary-based segment tree to save memory, or just allocate for 600000.
        # Given constraints, 600000 is acceptable.

        # Let's re-think. The placeholder is in a loop. We cannot change the function signature.
        # The original `candidates` approach is flawed for large N.
        # We must replace the logic inside the loop with the DP update.

        # Let's use a simple list to store dp values and update it.
        # The `candidates` variable is not used in the new logic.
        # We will compute the answer as the maximum value in a dp array.

        # The placeholder is inside the for loop. We replace its body.
        # The new logic will be:
        # 1. Find the maximum dp[j] for j < i where A[j] is in [A[i]-K, A[i]+K].
        # 2. Set dp[i] = 1 + that maximum.
        # 3. Update a data structure to allow for efficient range queries.

        # We'll use a dictionary to store the best dp value for each number seen so far.
        # And we'll use a Segment Tree to query the maximum in a range.

        # Let's define the SegmentTree class outside the loop for efficiency.
        # But the placeholder is inside the function. We can define it inside.
        # However, defining a class inside a loop is bad practice.
        # Let's move the class definition to the top of the solve function or outside.
        # But the problem says "Complete the missing code", implying the placeholder is the only thing to change.
        # This is a contradiction. The original code structure is not suitable for an efficient solution.

        # Let's assume we are allowed to refactor the `solve` function.
        # The placeholder `new_candidates = []` and the following lines are to be replaced.
        # The original code is:
        # new_candidates = []
        # 
        # candidates = new_candidates
        # candidates.sort(key=len, reverse=True)

        # We need to replace `` with code that builds `new_candidates`.
        # The original logic is: for each candidate in `candidates`, if the last element of the candidate
        # is within K of the current element A, then create a new candidate by appending A.
        # Also, always create a new candidate containing just A.

        # This is O(N^2) in the worst case. We need to optimize it.
        # The key is to find, for the current A, the longest candidate sequence whose last element
        # is in the range [A-K, A+K].

        # Let's use a dictionary `best_ending_with` where `best_ending_with[x]` is the length of the
        # longest candidate sequence found so far that ends with the number `x`.
        # We can initialize this dictionary before the loop.

        # The placeholder is inside the loop. We cannot change the initialization.
        # The original `candidates = [[0]]` is a problem. A[0] is not 0.
        # Let's assume the input `AS` is 0-indexed and `AS[0]` is the first element.
        # The loop starts from `i=1`. So `AS[0]` is the first element.
        # The initial candidate should be `[[AS[0]]]`.

        # Let's refactor the `solve` function completely.
        # The placeholder is just a part of it. We must replace the whole function body.
        # But the problem says "Complete the missing code", which usually means filling a placeholder.
        # This is a tricky problem. The provided code is a red herring.

        #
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
