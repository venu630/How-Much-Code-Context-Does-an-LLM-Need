# input()
# int(input())
# map(int, input().split())
# list(map(int, input().split()))
# list(map(int, list(input()))) # スペースがない数字リストを読み込み
import math
import fractions
import sys
import bisect
import heapq  # 優先度付きキュー(最小値取り出し)
import collections
from collections import Counter
from collections import deque
import pprint
import itertools

sr = lambda: input()
ir = lambda: int(sr())
lr = lambda: list(map(int, sr().split()))

"""nを素因数分解"""
"""2以上の整数n => [[素因数, 指数], ...]の2次元リスト"""


def factorization(n):
    arr = []
    temp = n
    if n == 1:
        return arr

    for i in range(2, int(-(-n ** 0.5 // 1)) + 1):
        if temp % i == 0:
            cnt = 0
            while temp % i == 0:
                cnt += 1
                temp //= i
            arr.append([i, cnt])

    if temp != 1:
        arr.append([temp, 1])

    if arr == []:
        arr.append([n, 1])

    return arr


# a^n
def power(a, n, mod):
    x = 1
    while n:
        if n & 1:
            x *= a % mod
        n >>= 1
        a *= a % mod
    return x % mod


# n*(n-1)*...*(l+1)*l
def kaijo(n, l, mod):
    if n == 0:
        return 1
    a = n
    tmp = n - 1
    while (tmp >= l):
        a = a * tmp % mod
        tmp -= 1
    return a

# Union Find
class UnionFind():
    def __init__(self, n):
        self.n = n
        self.parents = [-1] * n

    def find(self, x):
        if self.parents[x] < 0:
            return x
        else:
            self.parents[x] = self.find(self.parents[x])
            return self.parents[x]

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)

        if x == y:
            return

        if self.parents[x] > self.parents[y]:
            x, y = y, x

        self.parents[x] += self.parents[y]
        self.parents[y] = x

    def size(self, x):
        return -self.parents[self.find(x)]

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def members(self, x):
        root = self.find(x)
        return [i for i in range(self.n) if self.find(i) == root]

    def roots(self):
        return [i for i, x in enumerate(self.parents) if x < 0]

    def group_count(self):
        return len(self.roots())

    def all_group_members(self):
        return {r: self.members(r) for r in self.roots()}

    def __str__(self):
        return '\n'.join('{}: {}'.format(r, self.members(r)) for r in self.roots())

# 約数生成
def make_divisors(n):
    divisors = []
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n//i)

    divisors.sort()
    return divisors


inf = 10 ** 18
mod = 10 ** 9 + 7

n = ir()
csf = [lr() for i in range(n-1)]
ans = []
# We are at station i (1-indexed) and want to compute the earliest time to reach station N.
# We'll process from station i to station N, going through each intermediate station.
# For each station j from i to N-1, we have to take the train from j to j+1.
# The train from station j departs at times: S_j, S_j + F_j, S_j + 2*F_j, ...
# We arrive at station j at some time `current_time`. We need to find the earliest departure time `t` from station j
# such that t >= current_time and t is in the set {S_j + k * F_j for k >= 0}.
# The arrival time at station j+1 will be t + C_j.

# How to compute the earliest departure time from station j given current_time?
# If current_time <= S_j, we can take the first train at S_j.
# Otherwise, we need to find the smallest k such that S_j + k * F_j >= current_time.
#   k = ceil((current_time - S_j) / F_j)
# Then the departure time is S_j + k * F_j.

# We can compute this without floating point:
#   if current_time <= S_j:
#       departure = S_j
#   else:
#       # (current_time - S_j) is positive.
#       # k = ceil((current_time - S_j) / F_j)
#       # This is equivalent to (current_time - S_j + F_j - 1) // F_j
#       k = (current_time - S_j + F_j - 1) // F_j
#       departure = S_j + k * F_j

# Then we update current_time = departure + C_j and move to the next station.

# We need to do this for each starting station i from 1 to N.
# For station N, the answer is 0.

# The input `csf` is a list of (C_j, S_j, F_j) for j from 1 to N-1.
# We can precompute nothing and just simulate the journey for each i.

# Let's create the answer list `ans`.
# For i from 0 to N-1 (0-indexed station, which is station i+1):
#   if i == N-1 (station N), ans[i] = 0.
#   else:
#       current_time = 0
#       for j from i to N-2 (traverse stations i, i+1, ..., N-1):
#           C, S, F = csf[j]
#           if current_time <= S:
#               departure = S
#           else:
#               # k = ceil((current_time - S) / F)
#               k = (current_time - S + F - 1) // F
#               departure = S + k * F
#           current_time = departure + C
#       ans[i] = current_time

# We'll implement this logic.

ans = [0] * n
# If n is 1, the loop below won't run and we just print [0].
for i in range(n - 1):
    current_time = 0
    # We start at station i (0-indexed, which is station i+1)
    # and travel to stations i+1, i+2, ... N-1 (0-indexed)
    for j in range(i, n - 1):
        C, S, F = csf[j]
        if current_time <= S:
            departure = S
        else:
            # Calculate k: the smallest integer such that S + k*F >= current_time
            # k = ceil((current_time - S) / F)
            # Using integer arithmetic: (current_time - S + F - 1) // F
            k = (current_time - S + F - 1) // F
            departure = S + k * F
        current_time = departure + C
    ans[i] = current_time
for num in ans:
    print(num)
