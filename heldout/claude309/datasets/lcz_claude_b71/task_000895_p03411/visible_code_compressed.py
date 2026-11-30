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

# ... 








    def pos(self, x, y):
        # 壁も含めて0-indexed 元々の座標だけ考えると1-indexed
        return y * (self.w + 2) + x

# ... 








 
def solve():

    # ... 

    ans = 0
    [MASK]

    # ... 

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

# ... 