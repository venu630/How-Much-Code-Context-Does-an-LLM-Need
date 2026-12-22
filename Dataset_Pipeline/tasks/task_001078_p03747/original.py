def examA():
    N = I()
    A = LI()
    ans = 1
    flag = None
    for i in range(N-1):
        cur = A[i+1] - A[i]
        if not flag:
            if cur<0:
                flag = "d"
            elif cur>0:
                flag = "u"
        else:
            if cur<0 and flag=="u":
                flag = None
                ans += 1
            elif cur>0 and flag=="d":
                flag = None
                ans += 1
    print(ans)
    return

def examB():
    def bfs(n,V):
        W = [inf] * n
        W[0] = 0
        que = deque()
        que.append(0)
        while (que):
            now = que.popleft()
            nowW = W[now]
            if nowW==0:
                judge = 0
            elif nowW>0:
                judge = 1
            else:
                judge = -1
            if judge<0:
                cur = -1
            else:
                cur = 1

            for ne in V[now]:
                #print(now,ne)
                if cur+1<judge:
                    break
                if W[ne]!=inf:
                    continue
                W[ne] = nowW + cur
                que.append(ne)
                cur -= 2
        return W
    N, M = LI()
    V = [[]for _ in range(N)]
    for _ in range(M):
        a, b = LI()
        a -= 1; b -= 1
        V[a].append(b)
        V[b].append(a)

    L = bfs(N,V)
    D = defaultdict(int)
    minA = 0; maxA = 0
    for i,a in enumerate(L,start=1):
        if a!=inf:
            D[a] = i
            if a<minA:
                minA = a
            if a>maxA:
                maxA = a
    ans = []
    for i in range(minA,maxA+1):
        ans.append(D[i])
    print(len(ans))
    print(" ".join(map(str,ans)))
    return

def examC():
    N, L, T = LI()
    X = [[]for _ in range(N)]
    for i in range(N):
        cur = LI()
        cur.append(i)
        X[i] = cur
    #print(X)
    X.sort()
    conn = defaultdict(int)
    for j,[x,w,i] in enumerate(X):
        conn[i] = j

    X_R = []
    X_L = []
    flag_R = False
    for x,w,i in X:
        if w==1:
            if i==0:
                flag_R = True
            X_R.append([x,i])
        else:
            X_L.append([x,i])
    V = []
    for i in range(N):
        now = T if X[i][1]==1 else -T
        cur = (X[i][0] + now)%L
        cur = (cur+L)%L
        V.append(cur)
    change = 0
    if flag_R:
        stand = X_R[0][0]
    else:
        stand = X_L[0][0]
    for x,i in X_L if flag_R else X_R:
        cur = T//L
        if x>stand and x-stand>=T%L:
            cur += 1
        elif x<=stand and L+x-stand>=T%L:
            cur += 1
        change += cur
    to = change % N

    import numpy as np
    V = np.roll(V, to)

    ans = [0]*N
    for i in range(N):
        ans[i] = V[conn[i]]
    for v in ans:
        print(v)
    return

def examD():
    ans = 0
    print(ans)
    return

def examE():
    ans = 0
    print(ans)
    return

def examF():
    ans = 0
    print(ans)
    return

import sys,copy,bisect,itertools,heapq,math,random
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
def I(): return int(sys.stdin.readline())
def LI(): return list(map(int,sys.stdin.readline().split()))
def LSI(): return list(map(str,sys.stdin.readline().split()))
def LS(): return sys.stdin.readline().split()
def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet,_ep
mod = 10**9 + 7
mod2 = 998244353
inf = 10**18
_ep = 10**(-12)
alphabet = [chr(ord('a') + i) for i in range(26)]

if __name__ == '__main__':
    examC()

"""

"""