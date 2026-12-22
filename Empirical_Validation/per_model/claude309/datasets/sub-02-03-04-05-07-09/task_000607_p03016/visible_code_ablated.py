    import numpy as np
        repeat = 60
        local_doubling = [[] for _ in range(repeat+1)]
        local_doubling[0] = arr
            local_doubling[i+1] = np.dot(local_doubling[i],local_doubling[i])
                        local_doubling[i+1][h][w] %= MOD
        now = [[1 if i==j else 0 for i in range(n)]for j in range(n)]
                now = np.dot(now,local_doubling[i])
                            now[h][w] %= MOD
         
    L, A, B, M = LI()
    C = [0]*18
    cnt = L
    [MASK]
    X =  np.array([0,A,B])
        now = [[pow(10,i+1,M),0,0],[1,1,0],[0,1,1]]
        now = np.array(now)
        arr = powDetMod(3,now,C[i],M)
        X = np.dot(X,arr)%M

    ans = X[0]%M
    print(ans)
    

    N = I()
    R = [inf,-inf]
    L = [inf,-inf]
    U = [inf,-inf]
    D = [inf,-inf]
    X = [inf,-inf]
    Y = [inf,-inf]
        x,y,s = LSI()
        x,y = int(x),int(y)
            R[0] = x
            R[1] = x
            Y[0] = y
            Y[1] = y
            L[0] = x
            L[1] = x
            Y[0] = y
            Y[1] = y
            U[0] = y
            U[1] = y
            X[0] = x
            X[1] = x
            D[0] = y
            D[1] = y
            X[0] = x
            X[1] = x
        x = max(R[1]+t,L[1]-t,X[1])-min(R[0]+t,L[0]-t,X[0])
        y = max(U[1]+t,D[1]-t,Y[1])-min(U[0]+t,D[0]-t,Y[0])
             
         
    ans = inf
                T = (X[j] - R[i])
                ans = min(ans, calc_area(T))
                T = (L[i] - X[j])
                ans = min(ans, calc_area(T))
                T = (L[j] - R[i]) / 2
                ans = min(ans, calc_area(T))

                T = (Y[j] - U[i])
                ans = min(ans, calc_area(T))
                T = (D[i] - Y[j])
                ans = min(ans, calc_area(T))
                T = (D[j] - U[i]) / 2
                ans = min(ans, calc_area(T))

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

    examA()

"""
142
12 9 1445 0 1
asd dfg hj o o
aidn
"""