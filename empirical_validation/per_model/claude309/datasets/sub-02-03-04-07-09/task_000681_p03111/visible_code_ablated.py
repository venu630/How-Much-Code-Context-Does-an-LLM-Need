    N = DI()/dec(7)
    ans = N
    print(N)
    

    ans = 0
    print(ans)
    

    N, A, B, C = LI()
    L = [I()for _ in range(N)]
    loop = (1<<(2*N))
    ans = inf
    for l in range(loop):
        cost = 0
        bamboo_A = 0
        bamboo_B = 0
        bamboo_C = 0
        for j in range(N):
            [MASK]
            
        cost += abs(A-bamboo_A) + abs(B-bamboo_B) + abs(C-bamboo_C) - 30
        ans = min(ans,cost)

    print(ans)
    

    N = I()
    P = LI()
    O_ = [-1]*N
    start = P[0]-1
    for i in range(N):
        O_[P[i]-1] = i
    A = [1]*N
    B = [1]*N
    for i in range(start+1,N):
        cur = O_[i]-O_[i-1]
            A[i] = A[i-1] + (cur+1)
            B[i] = B[i-1] - 1
            A[i] = A[i-1] + 1
            B[i] = B[i-1] - (-cur+1)
    for i in range(start)[::-1]:
        cur = O_[i]-O_[i+1]
            B[i] = B[i+1] + (cur+1)
            A[i] = A[i+1] - 1
            B[i] = B[i+1] + 1
            A[i] = A[i+1] - (-cur+1)
        add = (1-A[0])
        for i in range(N):
            A[i] += add
        add = (1-B[-1])
        for i in range(N):
            B[i] += add

    print(" ".join(map(str,A)))
    print(" ".join(map(str,B)))
    

    

    ans = 0
    print(ans)
    


from decimal import getcontext,Decimal as dec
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

    examC()

"""
9
7 3 9 1 8 4 5 6 2
"""