#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
return list(map(int, sys.stdin.readline().split()))
return int(sys.stdin.readline())
return list(map(list, sys.stdin.readline().split()))
return list(sys.stdin.readline())[:-1]
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
    return l
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
    return l
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
    return l
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
    return l
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
    return

#B
    return

#C
    return

#D
    return

#E
    d = [(1,0),(-1,0),(0,1),(0,-1)]
    h,w = LI()
    s = SR(h)
    [MASK]
    print("Yes")
    return

#F
    a,b,c,X,Y = LI()
    ans = float("inf")
    for z in range(300001):
        if z%2 == 0:
            m = c*z
            x = z//2
            y = z//2
            m += a*max(0,X-x)
            m += b*max(0,Y-y)
            if m < ans:
                ans = m
    print(ans)
    return

#G
    n = I()
    x = LI()
    f = [(i,x[i]) for i in range(n)]
    f.sort(key = lambda x:x[1])
    g = [(f[i][0],i) for i in range(n)]
    g.sort(key = lambda x:x[0])
    for i in range(n):
        if g[i][1] < n//2:
            print(f[n//2][1])
        else:
            print(f[n//2-1][1])
    return

#H
    return

#I
    return

#J
    return

#Solve
if __name__ == "__main__":
    E()