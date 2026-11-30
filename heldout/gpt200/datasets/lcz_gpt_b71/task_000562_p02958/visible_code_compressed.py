#!/usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys, math, bisect, random, itertools
sys.setrecursionlimit(10**5)
input = sys.stdin.readline
sqrt = math.sqrt
bisect_left = bisect.bisect_left
bisect_right = bisect.bisect_right


def LI(): return list(map(int, input().split()))

# ... 


def LI_(): return list(map(lambda x: int(x)-1, input().split()))

# ... 



def LS(): return list(map(list, input().split()))

# ... 



def LIR(n): return [LI() for _ in range(n)]

# ... 





def LSR(n): return [LS() for _ in range(n)]
mod = 1000000007
inf = float('INF')

#A

# ... 


def B():
    n = II()
    p = LI()
    for j in range(n-1):
        if p[j] > p[j + 1]:
            break
        else:
            print("YES")
            return
    [MASK]
    print("NO")
    return

#C


def C():
    n = II()
    a = LI()
    b = LI()
    ans = 0
    for i in range(n):
        if a[i] >= b[i]:
            ans += b[i]
            continue
        ans += a[i]
        b[i] -= a[i]
        if a[i + 1] >= b[i]:
            ans += b[i]
            a[i + 1] -= b[i]
            continue
        ans += a[i + 1]
        a[i + 1] = 0
    print(ans)
    return

#D

# ... 

