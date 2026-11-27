
"""

https://atcoder.jp/contests/agc037/tasks/agc037_d

まず分かりやすさのため全部-1してMで割る
2番目の操作後に上から0行目には全部0 , 1行目には全部1…となればおk

すなわち、1番目の操作では各列に1個づつ数字が入るようにする必要がある
→これは貪欲にやればok・・・じゃない

ある列をうまくはめれば必ず次も可能？
→最後の列を考えると、足りない要素と残りの要素のsetは等しいのでokそう
→2部マッチング！

"""

from collections import defaultdict
from collections import deque

route = []

def Ford_Fulkerson_Func(s,g,lines,cost):

    global route
    N = len(cost)
    ans = 0
    queue = deque([ [s,float("inf")] ])

    ed = [True] * N
    ed[s] = False

    route = [0] * N
    route[s] = -1

    while queue:

        now,flow = queue.pop()
        if not ed[t] and cost[now][t] > 0:
            route[t] = now
            flow = min(flow, cost[now][t])
            if t == g:
                ans = flow
                return True,ans
            ed[t] = True
            queue.append([t,flow])
        for nxt in lines[now]:
            if not ed[nxt] and cost[now][nxt] > 0:
                route[nxt] = now
                nflow = min(flow, cost[now][nxt])
                if nxt == g:
                    ans = nflow
                    return True,ans
                ed[nxt] = True
                queue.append([nxt,nflow])
        break

    else:
        return False,ans


    t = g
    s = route[t]

    while s != -1:
        cost[s][t] -= flow
        if cost[s][t] == 0:
            lines[s].remove(t)

        if cost[t][s] == 0:
            lines[t].add(s)
        cost[t][s] += flow
        t = s
        s = route[t]

    return True,ans

def Ford_Fulkerson(s,g,lines,cost):

    ans = 0

    while True:
        fl,nans = Ford_Fulkerson_Func(s,g,lines,cost)

        if fl:
            ans += nans
            continue
        else:
            break
    
    return ans


from sys import stdin
import sys

N,M = map(int,stdin.readline().split())
B = [[None] * M for i in range(N)]

Bs = [[True] * M for i in range(N)]

A = []
for loop in range(N):

    a = list(map(int,stdin.readline().split()))
    
    lines = defaultdict(set)
    cost = [ [0] * (2*M+2) for i in range(2*M+2) ]
    for i in range(M):
        lines[2*M].add(i)
        cost[2*M][i] = 1
    for i in range(M):
        lines[M+i].add(2*M+1)
        cost[M+i][2*M+1] = 1
    for i in range(M):
        for j in range(M):
            if Bs[(a[j]-1)//M][i]:
                lines[i].add(j+M)
                cost[i][j+M] = 1

    #print (lines)
    Ford_Fulkerson(2*M,2*M+1,lines,cost)
    #print (cost)
    
    for i in range(M):
        for j in range(M):
            if Bs[(a[j]-1)//M][i] and cost[i][j+M] == 0:
                B[loop][i] = a[j]
                Bs[(a[j]-1)//M][i] = False
    
    #print (Bs)
for i in B:
    print (*i)

C = [[None] * M for i in range(N)]
for j in range(M):
    tmp = []
    for i in range(N):
        tmp.append(B[i][j])
    tmp.sort()
    for i in range(N):
        C[i][j] = tmp[i]

for i in C:
    print (*i)
