#!usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
return [int(x) for x in sys.stdin.readline().split()]
return int(sys.stdin.readline())
return [list(x) for x in sys.stdin.readline().split()]
    res = list(sys.stdin.readline())
        return res[:-1]
    return res
    return [I() for i in range(n)]
    return [LI() for i in range(n)]
    return [S() for i in range(n)]
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007


#A
    n = I()
    a = LI()
    s = sum([i%2 for i in a])
        print(0)
        print(n-2+(s%2))
    return

#B
    n,Q,L,R = LI()
    a = LI()
    a.sort()
    query = LIR(Q)
    l = -1
    r = n
    while r-l > 1:
        m = (l+r)>>1
        am = a[m]
        for q,x,s,t in query:
                    continue
                am += s
                am *= t
                    continue
                am -= s
                    am = -((-am)//t)
                    am //= t
            l = m
            r = m
    left = r
    l = 0
    r = n
    while r-l > 1:
        m = (l+r)>>1
        am = a[m]
        for q,x,s,t in query:
            [MASK]
            l = m
            r = m
    print(r-left)
    return

#C
    n = I()

    return

#D
    n = I()

    return

#E
    n = I()

    return

#F
    n = I()

    return

#G
    n = I()

    return

#H
    n = I()

    return

#I
    n = I()

    return

#J
    n = I()

    return

#Solve
    B()