from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
  sys.stdin.readline()
 sys.stdin.readline()
  sys.stdin.readline()
 sys.stdin.readline()
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
     
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
     
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
     
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
     
sys.setrecursionlimit(1000000)

    n = I()
    li = list("ixcm")
    k = [1,10,100,1000]
    d = {"i":1,"x":10,"c":100,"m":1000}
    f = ["i","x","c","m"]
    for _ in range(n):
        a,b = LS()
        s = 0
        for i in range(len(a)):
                a[i] = d[a[i]]
                    s += a[i-1]*a[i]
                    s += a[i]
                a[i] = int(a[i])

        for i in range(len(b)):
                b[i] = d[b[i]]
                    s += b[i-1]*b[i]
                    s += b[i]

                b[i] = int(b[i])
        ans = []
        while s != 0:
            i = int(math.log(s+0.1,10))
            m = s//k[i]
            s %= k[i]
                ans.append(m)
            ans.append(f[i])
        for i in ans:
            print(i,end="")
        print()
    

    d = [(0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1)]
    while 1:
        t,n = LI()
            
        f = defaultdict(lambda : 1)
        for i in range(n):
            x,y = LI()
            f[(x,y)] = 0
        x,y = LI()
        bfs = defaultdict(lambda : 1)
        q = deque()
        q.append((x,y,0))
        bfs[(x,y)] = 0
        ans = 1
        [MASK]
        print(ans)
    

    

    

    

    

    

    

    

    

    B()