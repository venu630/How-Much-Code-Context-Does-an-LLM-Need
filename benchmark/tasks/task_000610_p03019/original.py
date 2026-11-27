# for i, a in enumerate(iterable)
# q, mod = divmod(a, b)
# divmod(x, y) returns the tuple (x//y, x%y)
# manage median(s) using two heapq https://atcoder.jp/contests/abc127/tasks/abc127_f

import sys
sys.setrecursionlimit(10**7)
INF = 10 ** 18
MOD = 10 ** 9 + 7

from itertools import combinations, permutations # https://docs.python.org/ja/3/library/itertools.html
from math import factorial
def combinations_count(n, r):
    # faster than the following code
    # def combinations_count(n, r):
    #     return factorial(n) // (factorial(n - r) * factorial(r))
    if n - r < r: r = n - r
    if r == 0: return 1
    if r == 1: return n
    numerator = [n - r + k + 1 for k in range(r)]
    denominator = [k + 1 for k in range(r)]
    for p in range(2,r+1):
        pivot = denominator[p - 1]
        if pivot > 1:
            offset = (n - r) % p
            for k in range(p-1,r,p):
                numerator[k - offset] /= pivot
                denominator[k] /= pivot
    result = 1
    for k in range(r):
        if numerator[k] > 1:
            result *= int(numerator[k])
    return result
def combination_with_repetition_count(n, r):
    return combinations_count(n + r - 1, r)
from collections import deque, Counter # https://docs.python.org/ja/3/library/collections.html#collections.deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace,nlargest,nsmallest # https://docs.python.org/ja/3/library/heapq.html
from copy import deepcopy, copy # https://docs.python.org/ja/3/library/copy.html
from functools import reduce
from fractions import gcd # Deprecated since version 3.5: Use math.gcd() instead.
def gcds(numbers):
    return reduce(gcd, numbers)
def lcm(x, y):
    return (x * y) // gcd(x, y)
def lcms(numbers):
    return reduce(lcm, numbers, 1)

# set the inputs
    # open(0).read() is a convenient method:
    # ex) n, m, *x = map(int, open(0).read().split())
    #     min(x[::2]) - max(x[1::2])
    # ex2) *x, = map(int, open(0).read().split())
    #     don't forget to add comma after *x if only one variable is used
    # R = lambda: list(map(int, input2().split()))
    # old_R = lambda: list(map(int, input().split()))
    # ex1) n, k = R()
    # ex2) v = list(R())
    # ex3) bc = [list(R()) for _ in range(m)]

# n, x =2, 100
# blu = [[85, 2, 3],[60, 1, 1]]

n, x = 10, 1000
blu = [[451, 4593, 6263],[324, 310, 6991],[378, 1431, 7068],[71, 1757, 9218],[204, 3676, 4328],[840, 6221, 9080],[684, 1545, 8511],[709, 5467, 8674],[862, 6504, 9835],[283, 4965, 9980]]

# input2 = sys.stdin.readline
# R = lambda: list(map(int, input2().split()))
# n, x = R()
# blu = [R() for _ in range(n)]

# calculate
tests = [(b * l + (x - b) * u, i) for i, (b, l, u) in enumerate(blu)]
tests.sort(reverse=True)
point_Aoki = sum([b * l for b, l, _ in blu])
point_Taka = 0
ans = 0
for i, test in enumerate(tests):
    if point_Taka + test[0] >= point_Aoki:
        ans += i * x
        num_break_Aoki = test[1]
        break
    point_Taka += test[0]

(b, l, u) = blu[num_break_Aoki]
if point_Taka + b*l >= point_Aoki:
    q, mod = divmod(point_Aoki - point_Taka,l)
    ans += q
    if mod != 0:
        ans += 1
else:
    point_Taka += b * l
    ans += b
    q, mod = divmod(point_Aoki - point_Taka,u)
    ans += q
    if mod != 0:
        ans += 1

# output
# ex1) print(*l) => when l = [2, 5], printed 2 5 6
print(ans)