    N = I()
    ans = ((N+1)//2)/N
    print(ans)
    

    N, K = LI()
    H = [I()for _ in range(N)]
    H.sort()
    ans = inf
    for i in range(N-K+1):
        cur = H[i+K-1]-H[i]
            ans = cur
    print(ans)
    

    N = I()
    A = LI()
    ans = [0]*N
    C = Counter(A)
    base = 0
    for c in C.values():
        base += c*(c-1)//2
    for i in range(N):
        ans[i] = base - (C[A[i]]-1)
    for v in ans:
        print(v)
    

    N, K = LI()
    X = LI()
    L = []; R = [0]
    for x in X:
            L.append(-x)
            R.append(x)
    L.append(0)
    L = L[::-1]
    ans = inf
    for i in range(len(L)):
            
        cur = min(L[i] * 2 + R[K - i], L[i] + R[K - i] * 2)
            ans = cur
    print(ans)
    

    N, M = LI()
    X = [LI()for _ in range(N)]
    ans = 0
    [MASK]
    print(ans)
    

    ans = 0
    print(ans)
    

import sys,bisect,itertools,heapq,math,random
from copy import deepcopy
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
 readline()
 readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
global mod,mod2,inf,alphabet,_ep

sys.setrecursionlimit(10**7)

    examE()

"""
142
12 9 1445 0 1
asd dfg hj o o
aidn
"""