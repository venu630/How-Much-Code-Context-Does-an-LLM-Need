#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
import itertools
sys.setrecursionlimit(10**5)
stdin = sys.stdin
bisect_left = bisect.bisect_left
bisect_right = bisect.bisect_right
def LI(): return list(map(int, stdin.readline().split()))
def LF(): return list(map(float, stdin.readline().split()))
def LI_(): return list(map(lambda x: int(x)-1, stdin.readline().split()))
def II(): return int(stdin.readline())
def IF(): return float(stdin.readline())
def LS(): return list(map(list, stdin.readline().split()))
def S(): return list(stdin.readline().rstrip())
def IR(n): return [II() for _ in range(n)]
def LIR(n): return [LI() for _ in range(n)]
def FR(n): return [IF() for _ in range(n)]
def LFR(n): return [LI() for _ in range(n)]
def LIR_(n): return [LI_() for _ in range(n)]
def SR(n): return [S() for _ in range(n)]
def LSR(n): return [LS() for _ in range(n)]
mod = 1000000007
inf = float('INF')

#A
def A():
    n, k = LI()
    a = n - k
    if k == 1:
        print(0)
        return
    print(a)
    return

#B
def B():
    n = II()
    xy = LIR(n)
    pa = itertools.combinations_with_replacement(range(n), 2)
    ans = inf
    for xi, yi in pa:
        bf = 0
        x1,y1 = xy[xi]
        x2,y2 = xy[yi]
        p, q = x1 - x2, y1 - y2
        for xa, ya in pa:
            if not (xa == xi and yi == ya):
                x1,y1 = xy[xi]
                x2,y2 = xy[yi]
        
    return

#C
def C():
    m = II()
    a = LI()
    a.sort()
    check = [0] * m
    anslis = []
    ans = 0
    for i in range(m):
        if a[i] < 0:
            check[i] = 1
    if sum(check) % 2 == 1:
        ans = a[-1] + a[0]
        anslis.append((a[-1], a[0]))
        a = a[1:-1]
    else:
        ans = 0
    a.sort()
    if check.count(1) % 2 == 0:
        for i in range(0, len(a)-1, 2):
            ans += a[i+1] - a[i]
            anslis.append((a[i+1], a[i]))
    else:
        for i in range(0, len(a)-1, 2):
            if i == 0:
                ans += a[i+1] - a[i]
                anslis.append((a[i+1], a[i]))
            else:
                ans += a[i] - a[i-1]
                anslis.append((a[i], a[i-1]))
    print(ans)
    for a, b in anslis:
        print(a,b)
    return

#D
def D():
    return

#E
def E():
    return

#F
def F():
    return

#G
def G():
    return

#H
def H():
    return

#Solve
if __name__ == '__main__':
    C()
