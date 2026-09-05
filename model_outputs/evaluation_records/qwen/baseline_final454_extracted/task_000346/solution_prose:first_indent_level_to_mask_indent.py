import sys
from heapq import heappush, heappop
from collections import defaultdict

read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

in_n = lambda: int(readline())
in_nn = lambda: map(int, readline().split())
in_s = lambda: readline().rstrip().decode('utf-8')
in_nl = lambda: list(map(int, readline().split()))
in_nl2 = lambda H: [in_nl() for _ in range(H)]
in_map = lambda: [s == ord('.') for s in readline() if s != ord('\n')]
in_map2 = lambda H: [in_map() for _ in range(H)]
in_all = lambda: map(int, read().split())

INF = 10**18


class HeapSet:
    def __init__(self):
        self.minQue = []
        self.maxQue = []
        self.counter = defaultdict(lambda: 0)

    def insert(self, x):
        heappush(self.minQue, x)
        heappush(self.maxQue, -x)
        self.counter[x] += 1

    def delete(self, x):
        self.counter[x] = max(0, self.counter[x] - 1)

    def get_max(self):
        while self.maxQue and self.counter[-self.maxQue[0]] == 0:
            heappop(self.maxQue)
        return -self.maxQue[0] if self.maxQue else None

    def get_min(self):
        while self.minQue and self.counter[self.minQue[0]] == 0:
            heappop(self.minQue)
        return self.minQue[0] if self.minQue else None

    def __str__(self):

        min = []
        sl = sorted(list(set(self.minQue)))
        for i in range(len(sl)):
            if self.counter[sl[i]]:
                min += [sl[i]] * self.counter[sl[i]]

        return min.__str__()


def main():

    N, C = in_nn()
    xv = []

    for i in range(N):
        x, v = in_nn()
        xv.append((x, v))

    if N == 1:
        ans = 0
        x, v = xv[0]
        ans = max(ans, v - min(x, C - x))
        print(ans)
        exit()

    xv.sort()

    tsum = [0] * (N + 1)
    for i in range(N):
        tsum[i + 1] = tsum[i] + xv[i][1]

    for i in range(N):
        tsum[i + 1] -= xv[i][0]

    dmin = defaultdict(lambda: INF)
    dmin[0] = 0
    for i in range(1, N + 1):
        dmin[tsum[i]] = min(dmin[tsum[i]], xv[i - 1][0])

    rev_tsum = [0] * (N + 1)
    for i in range(N):
        rev_tsum[i + 1] = rev_tsum[i] + xv[N - 1 - i][1]

    for i in range(N):
        rev_tsum[i + 1] -= C - xv[N - 1 - i][0]

    heap = HeapSet()

    for i in range(N + 1):
        heap.insert(tsum[i])

    # print(tsum)
    # print(rev_tsum)
    # print(dmin)

    ans = 0
    for i in range(N + 1):
        # Current rightmost point we've reached is xv[i-1][0] (if i > 0)
        # We consider going right to some point, then returning left to collect points on the left
        # For the current prefix sum state tsum[i], we want to find the best matching suffix
        
        # The total value for a path that goes right to position xv[i-1][0] (if i>0) and then
        # goes left to collect some suffix points can be computed as:
        # tsum[i] + rev_tsum[j] for some j, but we need to ensure the path is feasible
        
        # We use the heap to maintain possible tsum values and find the maximum rev_tsum[i] + tsum[j]
        # where j <= i and the path is valid
        
        # For each i, we consider the suffix starting at position N-i (i points from the right)
        # The constraint is that the rightmost point in the left part should be <= leftmost point in right part
        # But since we sorted by x, and we're taking prefix and suffix, we need to ensure xv[i-1][0] <= xv[N-i][0]
        # However, since we process i from 0 to N, and the heap contains tsum values for all prefixes,
        # we can simply compute candidate = heap.get_max() + rev_tsum[i] and update ans
        
        # But we need to ensure that the prefix and suffix don't overlap in a way that violates the path constraint
        # Actually, the standard approach for this problem is:
        # ans = max(ans, rev_tsum[i] + max_{j: xv[j-1][0] <= xv[N-i][0]} tsum[j])
        # Since xv is sorted, xv[i-1][0] <= xv[N-i][0] when i-1 < N-i, i.e., 2*i < N+1
        # But the heap approach here maintains all prefix sums, and we need to ensure feasibility
        
        # Looking at the structure, the common solution is:
        # ans = max(ans, rev_tsum[i] + max_{j <= some_index} tsum[j])
        # We can maintain the maximum tsum value seen so far for valid prefixes
        
        # However, the provided code uses a HeapSet and inserts all tsum[i] initially
        # Then for each i, it should update ans using the current heap max and rev_tsum[i]
        # But we need to ensure that the prefix and suffix don't overlap
        
        # Actually, the standard solution for "collecting items on a line and returning to start" is:
        # Consider all ways to go right to some point, then left to some point, covering a contiguous segment
        # Or go left first then right. But since we start at 0 and must return, the optimal path is
        # either: 0 -> rightmost -> leftmost -> 0, or 0 -> leftmost -> rightmost -> 0
        
        # Given the code structure, it seems to be using a technique where:
        # tsum[i] represents the net value for collecting the first i points (sorted by x) if we go right to xv[i-1][0]
        # rev_tsum[i] represents the net value for collecting the last i points (sorted by x) if we go left to C - xv[N-i][0]
        
        # The key insight is that the optimal path can be decomposed as:
        # Go right to collect some prefix, then go left to collect some suffix (or vice versa)
        # But since we must return to 0, the total distance constraint is: 
        # For a path that goes right to position R and left to position L (L <= R), the total distance is 2*R if R >= |L|, or 2*|L| if |L| > R.
        
        # Given the complexity, and looking at the HeapSet usage, the missing code likely is:
        # Update ans with the best combination of prefix and suffix
        
        # Common pattern in such problems: ans = max(ans, heap.get_max() + rev_tsum[i])
        # But we need to ensure that the prefix and suffix are compatible (non-overlapping or properly ordered)
        
        # Since the heap contains all tsum values, and we process i from 0 to N, 
        # and rev_tsum[i] corresponds to taking i points from the right,
        # we need to make sure that the rightmost point in the prefix is <= leftmost point in the suffix
        
        # However, the provided code doesn't seem to track this constraint explicitly in the loop,
        # so likely the intended solution is simpler: just take the maximum over all combinations
        
        #

    print(ans)


if __name__ == '__main__':
    main()
