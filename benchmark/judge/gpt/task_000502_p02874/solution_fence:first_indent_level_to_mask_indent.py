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
def IR(n):
    return [I() for i in range(n)]
def LIR(n):
    return [LI() for i in range(n)]
def SR(n):
    return [S() for i in range(n)]
def LSR(n):
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007
class SegmentTree:
    def __init__(self, size, default, op = max):
        self.size = 2**size.bit_length()
        self.dat = [default]*(self.size*2)
        self.op = op

    def update(self, i, x):
        i += self.size
        self.dat[i] = x
        while i > 0:
            i >>= 1
            self.dat[i] = self.op(self.dat[i*2], self.dat[i*2+1])

    def add(self, i, x):
        i += self.size
        self.dat[i] = self.op(self.dat[i], x)
        while i > 0:
            i >>= 1
            self.dat[i] = self.op(self.dat[i], x)

    def get(self, a, b = None):
        if b is None:
            b = a + 1
        l, r = a + self.size, b + self.size
        res = None
        while r - l > 1:
            m = (l + r) >> 1
            if self.op == max:
                v = max(self.dat[l:m + self.size])
            else:
                v = min(self.dat[l:m + self.size])
            if res is None:
                res = v
            else:
                res = self.op(res, v)
            l = m
        if l < r:
            v = self.dat[l + self.size]
            if res is None:
                res = v
            else:
                res = self.op(res, v)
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
    L.sort()
    ans = 0
    left = [0,0]
    right = [0,0]
    k = 0
    l = 0
    for i in range(len(L)-1):
        x,y = L[i],L[i+1]
        l = bisect.bisect_right(R,x)
        rl = l
        rr = n
        while rr-rl > 1:
            m = (rr+rl) >> 1
            r = lmax.get(l,m+1)
            if r < y:
                rl = m
            else:
                rr = m
        r = rl
        for m in range(k,l):
            nx,ny = p[m]
            if left == [0,0]:
                left = [nx,ny]
            else:
                if left[0] < nx:
                    left[0] = nx
                if left[1] > ny:
                    left[1] = ny
        k = l
        if r+1 < n:
            right = [lm[r+1],p[r+1][1]]
        else:
            right = [0,0]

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
