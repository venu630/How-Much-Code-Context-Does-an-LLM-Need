#!usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random


def LI(): return [int(x) for x in sys.stdin.readline().split()]


def I(): return int(sys.stdin.readline())


def LS():return [list(x) for x in sys.stdin.readline().split()]


def S():
    res = list(sys.stdin.readline())
    if res[-1] == "\n":
        return res[:-1]
    return res

# ... 




def LSR(n):
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007


class SegmentTree:

# ... 



    def update(self, i, x):
        i += self.size
        self.dat[i] = x
        while i > 0:
            i >>= 1
            self.dat[i] = self.op(self.dat[i*2], self.dat[i*2+1])

# ... 



    def get(self, a, b = None):
        if b is None:
            b = a + 1
        l, r = a + self.size, b + self.size
        res = None
        [MASK]
        return res


def solve():

    n = I()
    p = LIR(n)
    f = defaultdict(lambda : 0)
    p.sort(key = lambda x:x[1])
    lm = [p[-1][0]]
    for i,j in p[:-1]:
        lm.append(max(i,lm[-1]))
    lm = lm[::-1]
    lmax = SegmentTree(n,0)
    rmin = SegmentTree(n,float("inf"),min)
    R = []

    for i in range(n):
        lmax.update(i,p[i][0])
        rmin.update(i,p[i][1])
        R.append(p[i][1])
    for i in range(n):
        x,y = p[i]
        f[x] = 1
        f[y] = 1
    L = list(f.keys())

    # ... 

        if left[0] >= left[1]:
            if right[0] >= right[1]:
                s = 0
            else:
                s = max(0,right[1]-right[0]+1)
        else:
            if right[0] >= right[1]:
                s = max(0,left[1]-left[0]+1)
            else:
                s = 0
        mid = [lmax.get(l,r+1),rmin.get(l,r+1)]
        s += max(0,mid[1]-mid[0]+1)
        if ans < s:
            ans = s
    print(ans)
    return
 

#Solve
if __name__ == "__main__":
    solve()