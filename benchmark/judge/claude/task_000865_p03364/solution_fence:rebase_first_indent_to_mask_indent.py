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
    g = []
    for i in range(n):
        g.append(getS())


    ans = 0
    Looking at the problem, I need to count pairs (A, B) where 0 ≤ A, B < N such that for all i, j: S[(i+A)%N][(j+B)%N] == S[(j+A)%N][(i+B)%N].

    The condition for a good board is: for every i, j (0-indexed): g[(i+A)%N][(j+B)%N] == g[(j+A)%N][(i+B)%N].

    Let me think about this more carefully. The second board has T[i][j] = S[(i+A)%N][(j+B)%N]. For it to be symmetric: T[i][j] == T[j][i], meaning S[(i+A)%N][(j+B)%N] == S[(j+A)%N][(i+B)%N].

    For each pair (A, B), I need to check all N² pairs (i, j). That's O(N³) which for N=300 is 27 million - should be feasible.

    But we can be smarter. For fixed (A, B), the condition is:
    For all i, j: g[(i+A)%N][(j+B)%N] == g[(j+A)%N][(i+B)%N]

    Let r = i+A mod N, c = j+B mod N. As i,j range over 0..N-1, r and c also range over 0..N-1 independently. So the condition becomes:
    For all r, c: g[r][c] == g[(r-A+c) % N ... wait let me redo.

    When i ranges 0..N-1, r = (i+A)%N ranges 0..N-1. Similarly c = (j+B)%N ranges 0..N-1.
    Then j+A = (c - B + A) mod N... let me think differently.

    The condition: g[(i+A)%N][(j+B)%N] == g[(j+A)%N][(i+B)%N]

    Let p = i+A mod N, q = j+B mod N. Then j+A mod N = (q - B + A) mod N = (q + (A-B)) mod N, and i+B mod N = (p - A + B) mod N = (p + (B-A)) mod N.

    So condition: g[p][q] == g[(q+(A-B))%N][(p+(B-A))%N] for all p, q.

    Let d = (A - B) % N. Condition: g[p][q] == g[(q+d)%N][(p-d)%N] for all p, q.

    So the condition only depends on d = (A-B) % N! For each d, I check if the condition holds, and if so, count how many (A,B) pairs give that d. For each d in 0..N-1, there are exactly N pairs (A, B) with (A-B)%N == d.

    So I just need to check for each d (0..N-1) whether g[p][q] == g[(q+d)%N][(p-d)%N] for all p, q. If yes, add N to the answer.

    for d in range(n):
        good = True
        for p in range(n):
            for q in range(n):
                if g[p][q] != g[(q+d)%n][(p-d)%n]:
                    good = False
                    break
            if not good:
                break
        if good:
            ans += n

    This is O(N³) which is 27M for N=300, should be fine.

    for d in range(n):
        good = True
        for p in range(n):
            for q in range(n):
                if g[p][q] != g[(q+d)%n][(p-d)%n]:
                    good = False
                    break
            if not good:
                break
        if good:
            ans += n

    print(ans)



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
