
import math
import sys

def nCr(n,r):
    return math.factorial(n) // (math.factorial(n-r) * math.factorial(r))

def wantp(n):

    wpl = []
    while n != p[n]:
        wpl.append(n)
        n = p[n]

    for i in wpl:
        p[i] = n
    return n


N,M = map(int,input().split())

link = [[False] * N for i in range(N)]

for i in range(M):

    A,B = map(int,input().split())
    A -= 1
    B -= 1

    link[A][B] = True
    link[B][A] = True


#まず普通にUnion-Findする
p = [i for i in range(N)]
rank = [1] * N
for i in range(N):

    for j in range(N):

            if i != j and (not link[i][j]):
                if wantp(i) == wantp(j):
                    continue
                pi = wantp(i)
                pj = wantp(j)
                if pi != pj:
                    if rank[pi] < rank[pj]:
                        p[pi] = pj
                    elif rank[pi] > rank[pj]:
                        p[pj] = pi
                    else:
                        p[pj] = pi
                        rank[pi] += 1
                    

dic = {} #親がキーで配列内に属す頂点を入れる(これで分類)

for i in range(N):
    np = wantp(i)
    if np not in dic:
        dic[np] = []
    dic[np].append(i)


side = [-1] * N #0と1サイドで分ける

for i in dic: #整合性の確認

    side[i] = 0
    for j in dic[i]:

        for k in dic[i]:
            if j != k and (not link[j][k]) and side[k] != -1:

                if side[j] == -1:
                    side[j] = side[k] ^ 1
                elif side[j] == side[k]:
                    print (-1)
                    sys.exit()

for i in dic: #整合性の確認2
    
    for j in dic[i]:

        for k in dic[i]:
            if j != k and (not link[j][k]) and side[k] != -1:

                if side[j] == side[k]:
                    print (-1)
                    sys.exit()



dic2 = {} #キーは先頭[0の数-1の数を入れる]

for i in range(N):
    np = wantp(i)
    if np not in dic2:
        dic2[np] = 0

    if side[i] == 0:
        dic2[np] += 1
    else:
        dic2[np] -= 1

allnum = [False] * 1401
allnum[0] = [True]

for i in dic2:
    dic2[i] = abs(dic2[i])

#dpで中心に一番近い数を求める

for i in dic2:
    nn = dic2[i]
    nall = [False] * 1401
    
    for j in range(1401):
        j -= 701
        if allnum[j]:
            nall[j + nn] = True
            nall[j - nn] = True

    allnum = nall.copy()

ans = float("inf")
for i in range(N):
    if nall[i] or nall[-1 * i]:
        a = (N-i) // 2
        b = (N+i) // 2

        nans = 0
        if a >= 2:
            nans += nCr(a,2)
        if b >= 2:
            nans += nCr(b,2)
        
        ans = min(nans,ans)

if ans == float("inf"):
    print (-1)
else:
    print (ans)
