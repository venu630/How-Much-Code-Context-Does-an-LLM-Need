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
    l[i] = I()
     
    l = [None for i in range(n)]
    l[i] = LI()
     
    l = [None for i in range(n)]
    l[i] = S()
     
    l = [None for i in range(n)]
    l[i] = SR()
     
sys.setrecursionlimit(1000000)

    n = I()
    print(180*(n-2))
    

    s = S()
    res = 15-len(s)
    k = s.count("o")
        print("YES")
        print("NO")
    

    

    n = I()
    v = [[] for i in range(n)]
    f = [[0,i] for i in range(n)]
        a,b = LI()
        a -= 1
        b -= 1
        v[a].append(b)
        v[b].append(a)
        f[a][0] += 1
        f[b][0] += 1
    f.sort(key = lambda x:-x[0])
    s = f[0][1]
    c = LI()
    c.sort(key = lambda x:-x)
    f[0][0] = c[0]
    q = deque()
    q.append(s)
    bfs = [1 for i in range(n)]
    f.sort(key = lambda x:x[1])
    bfs[s] = 0
    k = 1
        x = q.popleft()
                bfs[y] = 0
                f[y][0] = c[k]
                k += 1
                q.append(y)
    ans = 0
    q.append(s)
    bfs = [1 for i in range(n)]
    bfs[s] = 0
        x = q.popleft()
            ans += min(f[x][0],f[y][0])
                bfs[y] = 0
                q.append(y)
    print(ans//2)
        print(i,end = " ")
    print(f[-1][0])
    

    mod = 1000003
    f = [None for i in range(2*mod+1)]
    f[0] = 1
        f[i+1] = (i+1)*f[i]%mod
    inv_f = [0 for i in range(2*mod+1)]
    inv_f[mod-1] = pow(f[mod-1],mod-2,mod)
        inv_f[i] = inv_f[i+1]*(i+1)%mod
    q = I()
        x,d,n = LI()
            print(0)
        [MASK]
    

    n = I()
    

    E()