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
        # Consider going clockwise to eat first i sushi, then counterclockwise to eat some more
        # rev_tsum[i] represents net gain when going counterclockwise to eat first i sushi from the end
        # tsum[j] represents net gain when going clockwise to eat first j sushi
        # We want to find the best j such that tsum[j] - dmin[tsum[j]] + rev_tsum[i] >= 0
        # But actually, we need to consider: after going clockwise to eat j sushi (cost = position of j-th sushi),
        # then going counterclockwise to eat some sushi from the other side.
        # The key insight: if we go clockwise to eat j sushi, we spend xv[j-1][0] energy, and get tsum[j] + xv[j-1][0] nutrition.
        # Then if we go counterclockwise, we can eat some sushi from the end, but we need to account for the distance traveled.
        
        # Actually, the standard solution for this problem:
        # Option 1: Only go clockwise
        # Option 2: Only go counterclockwise
        # Option 3: Go clockwise to eat some sushi, then turn around and go counterclockwise to eat more
        # Option 4: Go counterclockwise to eat some sushi, then turn around and go clockwise to eat more
        
        # For options 3 and 4, we need to track the best net gain for each "prefix" in both directions
        
        # Let's compute:
        # clockwise[i] = total nutrition of first i sushi - distance to i-th sushi (clockwise)
        # counterclockwise[i] = total nutrition of last i sushi - distance to i-th sushi from end (counterclockwise)
        
        # But the code already computed:
        # tsum[i] = sum of nutrition of first i sushi - position of i-th sushi (which is clockwise[i])
        # rev_tsum[i] = sum of nutrition of last i sushi - (C - position of i-th from end) = nutrition - counterclockwise distance
        
        # Now, if we go clockwise to eat j sushi, then go counterclockwise to eat i sushi from the end,
        # the total net gain is: tsum[j] + (rev_tsum[i] - (C - xv[N-i][0]) + xv[j-1][0])? 
        # Actually, no. The correct formula is:
        # If we go clockwise to j-th sushi (at position x_j), then counterclockwise to eat i sushi from the end,
        # the total distance walked is: x_j + (C - x_{N-i}) (if x_j < x_{N-i}), but if we go past the starting point,
        # it's actually x_j + (x_j - (C - x_{N-i}))? No.
        
        # Standard solution approach:
        # Let A[i] = sum_{k=0}^{i-1} v_k - x_{i-1}  (net gain for going clockwise to eat first i sushi and stopping there)
        # Let B[i] = sum_{k=N-i}^{N-1} v_k - (C - x_{N-i})  (net gain for going counterclockwise to eat last i sushi and stopping there)
        
        # Then for going clockwise i sushi then counterclockwise j sushi:
        # net = A[i] + B[j] + x_{i-1}  (because after eating i sushi at x_{i-1}, to go counterclockwise to x_{N-j}, 
        # we need to walk from x_{i-1} to x_{N-j} counterclockwise, which is x_{i-1} + (C - x_{N-j})? 
        # Actually, the distance from x_{i-1} to x_{N-j} counterclockwise is (x_{i-1} - x_{N-j} + C) % C, but since x_{i-1} < x_{N-j} usually,
        # it's x_{i-1} + (C - x_{N-j}).
        # So total energy = x_{i-1} + (x_{i-1} + C - x_{N-j}) = 2*x_{i-1} + C - x_{N-j}
        # Total nutrition = sum(first i) + sum(last j)
        # Net = (sum(first i) + sum(last j)) - (2*x_{i-1} + C - x_{N-j})
        #     = (sum(first i) - x_{i-1}) + (sum(last j) - (C - x_{N-j})) - x_{i-1}
        #     = A[i] + B[j] - x_{i-1}
        
        # Similarly, for counterclockwise first then clockwise: net = A[i] + B[j] - (C - x_{N-j})
        
        # So we need to compute:
        # For each i (0<=i<=N), consider going clockwise i sushi, then counterclockwise j sushi (j>=0):
        #   candidate = A[i] + B[j] - x_{i-1}  (for i>0)
        # For each j (0<=j<=N), consider going counterclockwise j sushi, then clockwise i sushi (i>=0):
        #   candidate = A[i] + B[j] - (C - x_{N-j})  (for j>0)
        
        # We can precompute:
        # For clockwise first: for each i, we want max_{j} (B[j]) for j such that the sushi don't overlap (i+j <= N)
        # But since the sushi are in a circle and we're taking prefixes from both ends, i+j <= N is required.
        
        # However, the provided code uses a HeapSet to track tsum values and then iterates through rev_tsum.
        # Looking at the structure, it seems to be doing:
        # For each i (number of counterclockwise sushi), we want to find the best j (number of clockwise sushi) such that
        # the net gain is maximized.
        
        # The standard solution for this problem (from known AtCoder problems) is:
        # ans = max(0, 
        #           max_{0<=i<=N} (A[i]), 
        #           max_{0<=j<=N} (B[j]),
        #           max_{0<i+j<=N} (A[i] + B[j] - min(x_{i-1}, C - x_{N-j})))
        # But actually, the correct formula for the round trip is:
        #   If going clockwise i then counterclockwise j: net = A[i] + B[j] - x_{i-1}  (because you have to walk back from x_{i-1} to start to go counterclockwise? No.)
        
        # Let me re-derive:
        # Path 1: Start -> clockwise to x_{i-1} (eat i sushi), then counterclockwise to x_{N-j} (eat j sushi)
        #   Distance = x_{i-1} + (x_{i-1} + C - x_{N-j}) = 2*x_{i-1} + C - x_{N-j}
        #   Net = (sum_i + sum_j) - (2*x_{i-1} + C - x_{N-j})
        #        = (sum_i - x_{i-1}) + (sum_j - (C - x_{N-j})) - x_{i-1}
        #        = A[i] + B[j] - x_{i-1}
        #
        # Path 2: Start -> counterclockwise to x_{N-j} (eat j sushi), then clockwise to x_{i-1} (eat i sushi)
        #   Distance = (C - x_{N-j}) + (C - x_{N-j} + x_{i-1}) = 2*(C - x_{N-j}) + x_{i-1}
        #   Net = (sum_i + sum_j) - (2*(C - x_{N-j}) + x_{i-1})
        #        = (sum_i - x_{i-1}) + (sum_j - (C - x_{N-j})) - (C - x_{N-j})
        #        = A[i] + B[j] - (C - x_{N-j})
        
        # So we need:
        # candidate1 = A[i] + B[j] - x_{i-1} for i>=1, j>=0, i+j<=N
        # candidate2 = A[i] + B[j] - (C - x_{N-j}) for i>=0, j>=1, i+j<=N
        
        # We can precompute:
        # For clockwise first: for each i from 0 to N, let bestB[i] = max{ B[j] for j=0..N-i }
        # Then candidate1 = A[i] + bestB[N-i] - (x_{i-1} if i>0 else 0)
        # Similarly for counterclockwise first: bestA[j] = max{ A[i] for i=0..N-j }
        # candidate2 =

    print(ans)


if __name__ == '__main__':
    main()
