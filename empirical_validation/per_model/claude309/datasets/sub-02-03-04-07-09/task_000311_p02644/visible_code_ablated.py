    X = LI()
    for i in range(len(X)):
            ans = i+1
    print(ans)
    

    X, Y = LI()
    ans = "No"
    for i in range(X+1):
            ans = "Yes"
    print(ans)
    

    X, N = LI()
    P = LI()
    P = set(P)
    cur = inf
    ans = -1
    for i in range(-1,102):
            
        now = abs(i-X)
            ans = i
            cur = now
    print(ans)
    

        divisors = []
        for i in range(1, int(n ** 0.5) + 1):
                divisors.append(i)
                    divisors.append(n // i)
         
    N = I()
    A = LI()
    C = set()
    n = 10**6+1
    D = [False]*n
    ans = 0
    for a in A:
            D[a] = False
            
        D[a] = True
        C.add(a)

    for a in C:
        for i in range(2,1+n//a):
            D[i*a] = False
    ans = sum(D)
    print(ans)
    

    N, Q = LI()
    AB = [LI()for _ in range(N)]



    ans = 0
    print(ans)
    

    H, W, K = LI()
    x1,y1,x2,y2 = LI()
    x1 -= 1; y1 -= 1; x2 -= 1; y2 -= 1
    C = [SI()for _ in range(H)]

        distance = [[inf] * w for _ in range(h)]

            queue = deque()
            queue.append(s)
            distance[s[0]][s[1]] = 0
            [MASK]

             

         
    L = bfs_grid(H,W,(x1,y1),C)
    ans = L[x2][y2]
        ans = -1
    print(ans)
    

from decimal import Decimal as dec
import sys,bisect,itertools,heapq,math,random
from copy import deepcopy
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
 input()
 sys.stdin.readline()
 input()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
global mod,mod2,inf,alphabet,_ep

sys.setrecursionlimit(10**7)

    examF()

"""
142
12 9 1445 0 1
asd dfg hj o o
aidn
"""