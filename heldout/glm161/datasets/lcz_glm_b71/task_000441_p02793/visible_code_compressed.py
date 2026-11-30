import sys
import math
import copy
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

# ... 




def isPrimeMR(n):
    d = n - 1
    d = d // (d & -d)
    L = [2]
    for a in L:
        t = d
        y = pow(a, t, n)
        if y == 1: continue
        while y != n - 1:
            y = (y * y) % n
            if y == 1 or t == n - 1: return 0
            t <<= 1
    return 1

# ... 




def primeFactor(n):
    i = 2
    ret = {}
    rhoFlg = 0
    [MASK]

    if n > 1: ret[n] = 1
    if rhoFlg: ret = {x: ret[x] for x in sorted(ret)}
    return ret



def solve():
    n = getN()
    nums = getList()
    d = dict()
    for num in nums:
        res = primeFactor(num)
        for k, v in res.items():
            if k not in d:
                d[k] = v
            elif d[k] < v:
                d[k] = v


    big = 1
    for k, v in d.items():
        big *= pow(k, v, MOD)
        big %= MOD
    ans = 0
    for num in nums:
        ans += big * divide(num)
        ans %= MOD

    print(ans)



def main():
    n = getN()
    for _ in range(n):
        solve()

    return
if __name__ == "__main__":
    # main()
    solve()