from collections import Counter,defaultdict,deque
import sys
import bisect
import math
import itertools
import string
import queue
import copy
from heapq import heappop, heappush
input = sys.stdin.readline
sys.setrecursionlimit(10**8)
mod = 10**9+7

def inp(): # n=1
    return int(input())
def inpm(): # x=1,y=2
    return map(int,input().split())
def inpl(): # a=[1,2,3,4,5,...,n]
    return list(map(int, input().split()))
def inpls(): # a=['1','2','3',...,'n']
    return list(input().split())
def inplm(n): # x=[] 複数行
    return list(int(input()) for _ in range(n))
def inpll(n): # [[1,1,1,1],[2,2,2,2],[3,3,3,3]]
    return sorted([list(map(int, input().split())) for _ in range(n)])
def sortx(x,n,k):
    if k == 0:x.sort(key=lambda y:y[1,n])
    else:x.sort(reversed=True, key=lambda y:y[1,n])
def graph():
    n=inp()
    g=[[] for _ in range(n)]
    for i in range(n):
        a=inp()
        a-=1
        g[i].append(a)
        g[a].append(i)
    return n,g
def graphm():
    n,m=inpm()
    g=[[] for _ in range(n)]
    for _ in range(m):
        a,b,w=inpm()
        a-=1
        b-=1
        g[a].append((b,w))
        g[b].append((a,w))
    return n,m,g

def dijkstra(s,n,g): # sからの最短距離 頂点数n
    s -= 1
    que = []
    d = [10**15 for _ in range(n)]
    d[s] = 0
    heappush( que,(0,s) )
    while len(que)>0:
        p =  heappop(que)
        v = p[1]
        if d[v] < p[0]:
            continue
        for i in range(len(g[v])):
            edge = g[v][i]
            if d[edge[0]] > d[v] + edge[1]:
                d[edge[0]] = d[v] + edge[1]
                heappush( que,(d[edge[0]] , edge[0]) )
    return d

# def Knapsack1(W,w,v): # n個の品物(重さw[i],価値v[i]) 総重量W以内での価値の最大化 計算量O(W*N)
#     n=len(w)
#     # dp[i][j] : i番目の品物で重さj以下の価値の最大値
#     dp=[[0 for _ in range(W+1)] for _ in range(n+1)]
#     for i in range(1,n+1):
#         for j in range(W+1):
#             dp[i][j]=max( dp[i][j],dp[i-1][j] )
#             if j >= w[i-1]:
#                 dp[i][j]=max(dp[i][j],dp[i-1][j-w[i-1]]+v[i-1])
#     print(dp)
#     print(max(dp[n]))
def Knapsack2(W,w,v): # n個の品物(重さw[i],価値v[i]) 価値iを達成する重量の最小化 計算量O(V*N)
    n=len(w)
    v_max=sum(w)+W+10
    # dp[i] : 価値iの組み合わせを達成する重量の最小値
    dp=[[10**10,10**10] for _ in range(v_max+1)]
    dp[0]=[0,0]
    for i in range(n):
        for j in range(v_max,v[i]-1,-1):
            if j >= v[i]:
                dp[j]=[ min(dp[j][0],dp[j-v[i]][0]+w[i]) , min(dp[j][0],dp[j-v[i]][0]+w[i])-w[i] ] 
    ans=0
    for i in range(v_max+1):
        if dp[i][1]<=W-0.5:
            ans=i
    print(ans)

def main():
    n,t=inpm()
    a=[]
    b=[]
    for _ in range(n):
        x,y=inpm()
        a.append(x)
        b.append(y)
    Knapsack2(t,a,b)


if __name__ == "__main__":
    main()


