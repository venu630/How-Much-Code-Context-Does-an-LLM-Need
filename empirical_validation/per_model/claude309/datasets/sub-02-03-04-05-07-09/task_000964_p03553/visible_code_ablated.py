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


    


    

        bfs_map = [-1 for i in range(n)]
        bfs_map[s] = 0
        q = deque()
        q.append(s)
        fin = False
        [MASK]

             
        path = [None]*(bfs_map[g]+1)
        m = float("inf")
        path[bfs_map[g]] = g
        y = g
                    path[i] = x
                        m = c[x][y]
                    y = x
                    
         

        f = 0
            p,m = bfs(s,g,n)
            
            f += m
                c[p[i]][p[i+1]] -= m
                c[p[i+1]][p[i]] += m
         

    n = I()
    a = LI()
    e = n+2
    ma = 10**9
    c = [[0]*e for i in range(e)]
    v = [[] for i in range(e)]
        d = i+1
        j = 2*d
        c[0][d] = ma
        v[0].append(d)
        v[d].append(0)
        c[d][n+1] = ma-a[i]
        v[d].append(n+1)
        v[n+1].append(d)
            c[j][d] = float("inf")
            v[j].append(d)
            v[d].append(j)
            j += d
    print(ma*n-ford_fulkerson(0,n+1,c,e))
    


    


    


    

    C()