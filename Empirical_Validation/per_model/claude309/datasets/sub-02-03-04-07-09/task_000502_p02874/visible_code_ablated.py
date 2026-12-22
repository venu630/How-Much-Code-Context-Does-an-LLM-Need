from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
     sys.stdin.readline()
 sys.stdin.readline()
     sys.stdin.readline()
    res = list(sys.stdin.readline())
         
     
         
         
         
         

sys.setrecursionlimit(1000000)
        self.size = 2**size.bit_length()
        self.dat = [default]*(self.size*2)
        self.op = op

        i += self.size
        self.dat[i] = x
        while i > 0:
            i >>= 1
            self.dat[i] = self.op(self.dat[i*2], self.dat[i*2+1])

        i += self.size
        self.dat[i] = self.op(self.dat[i], x)
        while i > 0:
            i >>= 1
            self.dat[i] = self.op(self.dat[i], x)

            b = a + 1
        l, r = a + self.size, b + self.size
        res = None
        [MASK]
         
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
                rl = m
                rr = m
        r = rl
        for m in range(k,l):
            nx,ny = p[m]
                left = [nx,ny]
                    left[0] = nx
                    left[1] = ny
        k = l
            right = [lm[r+1],p[r+1][1]]
            right = [0,0]

                s = 0
                s = max(0,right[1]-right[0]+1)
                s = max(0,left[1]-left[0]+1)
                s = 0
        mid = [lmax.get(l,r+1),rmin.get(l,r+1)]
        s += max(0,mid[1]-mid[0]+1)
            ans = s
    print(ans)
    

    solve()