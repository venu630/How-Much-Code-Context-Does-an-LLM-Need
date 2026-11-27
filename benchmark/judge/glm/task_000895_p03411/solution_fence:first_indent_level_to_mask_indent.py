import sys
import math
import copy
import random
from heapq import heappush, heappop, heapify
from functools import cmp_to_key
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque, Counter
# sys.setrecursionlimit(1000000)

# input aliases
input = sys.stdin.readline
getS = lambda: input().strip()
getN = lambda: int(input())
getList = lambda: list(map(int, input().split()))
getZList = lambda: [int(x) - 1 for x in input().split()]

INF = float("inf")
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)

def nck(n, k, kaijyo):
    return (npk(n, k, kaijyo) * divide(kaijyo[k])) % MOD

def npk(n, k, kaijyo):
    if k == 0 or k == n:
        return n % MOD
    return (kaijyo[n] * divide(kaijyo[n-k])) % MOD

def fact_and_inv(SIZE):
    inv = [0] * SIZE  # inv[j] = j^{-1} mod MOD
    fac = [0] * SIZE  # fac[j] = j! mod MOD
    finv = [0] * SIZE  # finv[j] = (j!)^{-1} mod MOD
    inv[1] = 1
    fac[0] = fac[1] = 1
    finv[0] = finv[1] = 1
    for i in range(2, SIZE):
        inv[i] = MOD - (MOD // i) * inv[MOD % i] % MOD
        fac[i] = fac[i - 1] * i % MOD
        finv[i] = finv[i - 1] * inv[i] % MOD

    return fac, finv

def renritsu(A, Y):
    # example 2x + y = 3, x + 3y = 4
    # A = [[2,1], [1,3]])
    # Y = [[3],[4]] または [3,4]
    A = np.matrix(A)
    Y = np.matrix(Y)
    Y = np.reshape(Y, (-1, 1))
    X = np.linalg.solve(A, Y)

    # [1.0, 1.0]
    return X.flatten().tolist()[0]

class TwoDimGrid:
    # 2次元座標 -> 1次元
    def __init__(self, h, w, wall="#"):
        self.h = h
        self.w = w
        self.size = (h+2) * (w+2)
        self.wall = wall
        self.get_grid()
        # self.init_cost()

    def get_grid(self):
        grid = [self.wall * (self.w + 2)]
        for i in range(self.h):
            grid.append(self.wall + getS() + self.wall)

        grid.append(self.wall * (self.w + 2))
        self.grid = grid
    def init_cost(self):
        self.cost = [INF] * self.size

    def pos(self, x, y):
        # 壁も含めて0-indexed 元々の座標だけ考えると1-indexed
        return y * (self.w + 2) + x
    def getgrid(self, x, y):
        return self.grid[y][x]
    def get(self, x, y):
        return self.cost[self.pos(x, y)]
    def set(self, x, y, v):
        self.cost[self.pos(x, y)] = v
        return
    def show(self):
        for i in range(self.h+2):
            print(self.cost[(self.w + 2) * i:(self.w + 2) * (i+1)])
    def showsome(self, tgt):
        for t in tgt:
            print(t)
        return
    def showsomejoin(self, tgt):
        for t in tgt:
            print("".join(t))
        return

    def search(self):
        grid = self.grid
        move = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        move_eight = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
        # for i in range(1, self.h+1):
        #     for j in range(1, self.w+1):
        #         cx, cy = j, i
        #         for dx, dy in move_eight:
        #             nx, ny = dx + cx, dy + cy

def solve():
    n = getN()
    anums = []
    bnums = []
    for i in range(n):
        anums.append(getList() + [0])
    for i in range(n):
        anums.append(getList() + [1])

    anums.sort()
    aaa = []
    ans = 0
    aaa = []
    ans = 0
    # We have sorted all points (red and blue) by x-coordinate.
    # Now, we process them from left to right.
    # We'll maintain a list of available blue points' y-coordinates that we have seen so far.
    # For each red point, we want to find the blue point with the smallest y-coordinate
    # that is larger than the red point's y-coordinate. This greedy choice maximizes the
    # number of pairs.

    # Separate red and blue points after sorting.
    reds = []
    blues = []
    for point in anums:
        if point[2] == 0: # red point
            reds.append(point)
        else: # blue point
            blues.append(point)

    # We'll use a list to keep track of the y-coordinates of available blue points.
    # We'll use bisect to efficiently find the smallest y-coordinate that is larger
    # than the current red point's y-coordinate.
    available_blue_ys = []

    # Iterate through the sorted list of points.
    # We only care about red points for forming pairs.
    for r_x, r_y, _ in reds:
        # We need to find a blue point (c, d) such that c > r_x and d > r_y.
        # Since the list is sorted by x, all blue points we've seen so far have c >= r_x.
        # We need to find blue points with c > r_x. We can do this by checking the next points.
        # However, a more efficient way is to iterate through the sorted list and
        # when we see a blue point, add its y-coordinate to `available_blue_ys`.
        # When we see a red point, we try to match it with an available blue point.

        # The provided code structure is a bit unusual. Let's re-implement the logic
        # based on the common greedy solution for this problem.

    # Common greedy solution:
    # 1. Sort all blue points by x-coordinate.
    # 2. Sort all red points by x-coordinate.
    # 3. For each red point, find the blue point with the smallest y-coordinate
    #    that is larger than the red point's y-coordinate and has a larger x-coordinate.

    # Let's re-extract the points from the input for clarity.
    red_points = []
    blue_points = []
    for _ in range(n):
        a, b = getList()
        red_points.append((a, b))
    for _ in range(n):
        c, d = getList()
        blue_points.append((c, d))

    # Sort blue points by x-coordinate
    blue_points.sort()
    # Sort red points by y-coordinate in descending order.
    # This allows us to use a greedy approach with a max-heap (or min-heap with negative values).
    # We want to match the red point with the largest y first, to leave smaller y's
    # for other blue points.
    red_points.sort(key=lambda p: p[1], reverse=True)

    # We'll use a min-heap to store the x-coordinates of blue points that are candidates
    # for pairing with the current red point.
    heap = []
    ans = 0
    blue_idx = 0

    # Iterate through red points from largest y to smallest y.
    for r_x, r_y in red_points:
        # Add all blue points with x-coordinate > r_x to the heap.
        # Since blue_points are sorted by x, we can iterate through them once.
        while blue_idx < n and blue_points[blue_idx][0] < r_x:
            # This blue point's x is smaller than the current red's x, so it cannot be paired.
            # We skip it.
            blue_idx += 1

        # Now, add all blue points with x-coordinate > r_x to the heap.
        # We need to find all blue points with x > r_x. The above while loop finds the first
        # blue point with x >= r_x. Let's adjust the logic.
        # We should add blue points with x > r_x.
        # Let's re-scan the blue points for each red point. This is O(N^2) but N is 100.
        # A more efficient way is to iterate through blue points once.
        # Let's use the common greedy algorithm:
        # 1. Sort blue points by x.
        # 2. Sort red points by y descending.
        # 3. Use a pointer for blue points and a heap for their y-coordinates.

        # Let's restart the logic with the common approach.
        pass

    # Let's implement the standard greedy solution for this problem.
    # 1. Sort blue points by x-coordinate.
    blue_points.sort()
    # 2. Sort red points by y-coordinate in descending order.
    red_points.sort(key=lambda p: p[1], reverse=True)

    heap = []
    ans = 0
    blue_idx = 0

    for r_x, r_y in red_points:
        # Add all blue points with x-coordinate < r_x to the heap.
        # These are potential candidates for pairing with red points we've seen so far.
        # We are iterating red points from high y to low y.
        # For the current red point (r_x, r_y), we want to find a blue point (c, d)
        # such that c > r_x and d > r_y.
        # We can add blue points with c > r_x to a list of candidates.
        # Then, from these candidates, we pick the one with the smallest d > r_y.
        # This is equivalent to:
        # - Iterate through blue points. For each blue point (c, d), if c > r_x, add d to a list.
        # - Then, find the smallest d in that list that is > r_y.
        # To do this efficiently, we can use a heap.

        # Let's iterate through blue points and add their y-coordinates to a heap
        # if their x-coordinate is greater than the current red's x-coordinate.
        # We need to do this for each red point.
        # This is O(N^2 log N) which is acceptable for N=100.

        # Clear the heap for the current red point
        heap = []
        for c, d in blue_points:
            if c > r_x:
                # This blue point is a candidate. We want the one with the smallest d > r_y.
                # We can use a min-heap.
                heappush(heap, d)

        # Now, find the smallest d in the heap that is > r_y.
        while heap:
            d = heappop(heap)
            if d > r_y:
                ans += 1
                break # This blue point is now used.

    print(ans)
    print(ans)
    #
    # an = [(max(x[0], x[1]), 0) for x in anums]
    # bn = [(min(x[0], x[1]), 1) for x in bnums]
    #
    # li = []
    # for ann in an:
    #     li.append(ann)
    # for bnn in bn:
    #     li.append(bnn)
    #
    # li.sort()
    # ac = 0
    # ans = 0
    # for l in li:
    #     if l[1] == 0:
    #         ac += 1
    #     else:
    #         if ac:
    #             ans += 1
    #             ac -= 1
    #
    # print(ans)


def main():
    n = getN()
    for _ in range(n):
        s = "".join([random.choice(["F", "T"]) for i in range(20)])
        print(s)
        solve(s, 1, 0)

    return
if __name__ == "__main__":
    # main()
    solve()
