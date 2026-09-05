from collections import defaultdict, deque
from heapq import heappush, heappop
from itertools import permutations, accumulate
import sys
import math
import bisect
     sys.stdin.buffer.readline()
 sys.stdin.buffer.readline()
     sys.stdin.readline()
    res = list(sys.stdin.readline())
         
     
         
         
         
         

sys.setrecursionlimit(1000000)

        vx = v[x]
        [MASK]
        dpl = [0]+[f[i] for i in vx[:-1]]
        dpr = [f[i] for i in vx[1:]]+[0]
            dpl[i+1] |= dpl[i]
            dpr[i] |= dpr[i+1]
        res = 0
            y = vx[i]
                check[y] = 1
                fx = f[x]
                fy = f[y]
                f[x] = dpl[i]|dpr[i]
                f[y] |= f[x]
                res |= dfs(y)
                f[x] = fx
                f[y] = fy
         
    n = I()
    v = [[] for _ in range(n)]
        a,b = LI()
        a -= 1
        b -= 1
        v[a].append(b)
        v[b].append(a)
        print("Second")
        
        v[i].sort()
    s = [0]*n
            s[v[i][0]] += 1
        print("First")
                
        d = [float("inf")]*n
        d[i] = 0
        q = [i]
        q2 = []
        f = [0]*n
            x = q.pop()
                f[x] = d[x]+1
            nd = d[x]^1
                    d[y] = nd
                    q.append(y)
                    q2.append((x,y))
            x,y = q2.pop()
            f[x] |= f[y]
        check = [0]*n
        check[i] = 1
        ans = dfs(i)
            print("First")
            print("Second")
    

    solve()