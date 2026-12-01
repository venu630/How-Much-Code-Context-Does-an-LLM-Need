
"""

https://atcoder.jp/contests/agc029/tasks/agc029_f

方針:頂点1とすべてつなげたい
→1が入ってる場合、1 & ナニカを選べばいい
→そうでない場合、既に選択済み & 新規点を選べばよい

小さい集合から選択するべき論はそうかも
→むしろ登場回数が少ない頂点から選択するべき？

→登場回数が2回の頂点2つがある
→互いの選択で影響しあうのは重なってる場合

各集合で取るより1から遠い点は残りの集合の中での登場回数がすくない点から貪欲に？
→おｋそう

あとはこれでループが生まれないことを証明
→おｋ

まずいのは、選択によって不可能集合を作ってしまうこと

=====再挑戦=====

方針は、1が入ってるやつは 1&ナニカを選ぶ
それ以外は新規を選ぶ
→マッチング
→dinicなら高速に行ける

"""

from collections import defaultdict
from collections import deque

def Dinic_DFS(v,g,maxflow,lines,cost,level):
    if v == g:
        return maxflow

    realflow = 0
    tmp = [i for i in lines[v]]
    for nex in tmp:
        if level[nex] > level[v]:
            
            plusflow = Dinic_DFS(nex,g,min(maxflow , cost[v][nex]),lines,cost,level)
            cost[v][nex] -= plusflow
            if cost[v][nex] == 0:
                lines[v].remove(nex)
            if cost[nex][v] == 0:
                lines[nex].add(v)
            cost[nex][v] += plusflow
            
            realflow += plusflow
            maxflow -= plusflow

            if maxflow <= 0:
                return realflow

    return realflow

def Dinic(s,g,lines,cost):

    N = len(cost)
    ans = 0

    while True:

        #bfs
        q = deque([s])
        level = [float("inf")] * N
        level[s] = 0
        while q:
            now = q.popleft()
            #print (now)
            for nex in lines[now]:

                if level[nex] > level[now] + 1:
                    level[nex] = level[now] + 1
                    q.append(nex)

        if level[g] == float("inf"):
            return ans

        #dfs
        delta_flow = Dinic_DFS(s,g,float("inf"),lines,cost,level)
        while delta_flow > 0:
            ans += delta_flow
            delta_flow = Dinic_DFS(s,g,float("inf"),lines,cost,level)
            

import sys
from sys import stdin

N = int(stdin.readline())
w = []
vtoc = [ [] for i in range(N)]  #頂点から属す集合を逆引き

for loop in range(N-1):
    
    cw = list(map(int,input().split())) 

    for i in range(1,cw[0]+1):
        cw[i] -= 1
        vtoc[cw[i]].append(loop)

    w.append(cw[1:])

#二部マッチングを求める　集合N-1個と数字N-1個をマッチング
#フロー始点を0,終点をNにしよう

lines = defaultdict(set)
cost = [ defaultdict(int) for i in range(2*N) ]
for i in range(1,N):
    lines[0].add(i)
    cost[0][i] = 1
for i in range(N+1,2*N):
    lines[i].add(N)
    cost[i][N] = 1
for i in range(N-1):
    for j in w[i]:
        if j != 0:
            lines[i+1].add(N + j)
            cost[i+1][N + j] =  1
flow = Dinic(0,N,lines,cost)
if flow != N-1:
    print (-1)
    sys.exit()

newv = [None] * (N-1)
for i in range(N-1):
    for j in w[i]:
        if j != 0 and cost[i+1][N + j] == 0:
            newv[i] = j
            break

end = [False] * N
q = deque([0])
ans = [None] * (N-1)

while len(q) > 0:
    nv = q.popleft()
    for c in vtoc[nv]:
        if not end[newv[c]]:
            ans[c] = (nv+1,newv[c]+1)
            end[newv[c]] = True
            q.append(newv[c])
if None not in ans:
    for i in ans:
        print (*i)
else:
    print (-1)



"""
#一転更新区間取得のセグ木とRMQである(最大取得したいなら負で突っ込めばおｋ？)
#query区間左,右は実際に求めたい区間(半開区間なので右は+1しておくこと)
#注目ノード番号は0でOK
#担当範囲左,担当範囲右　は、それぞれ　0 , (len(セグ木)+1)//2 にしておくこと

def make_ST(n,first): #firstで初期化された、葉がn要素を超えるように2のべき乗個用意されたリストを返す

    i = 0
    ret = []
    while 2 ** (i-1) < n:

        for j in range(2 ** i):
            ret.append(first)

        i += 1

    return ret

def RMQ_update_point(num,point,tree): #葉のindex(0-origin)がpointの要素をnumにする/treeはセグ木

    i = (len(tree) - 1) // 2 + point
    tree[i] = num
    while i > 0:
        i = (i - 1) // 2
        tree[i] = min(tree[i * 2 + 2] , tree[i * 2 + 1])

    return

def RMQ_query(a,b,k,l,r,tree): #query区間左,右,注目ノード番号,担当範囲左,担当範囲右,木

    if r <= a or b <= l: #区間が完全にかぶらない場合inf
        return ( float("inf") , float("inf") )
    
    if a <= l and r <= b: #区間が完全に含まれる場合自分
        return tree[k]

    c1 = RMQ_query(a,b,2*k+1,l,(l+r)//2,tree)
    c2 = RMQ_query(a,b,2*k+2,(l+r)//2,r,tree)   

    return min(c1,c2)

import sys
from collections import deque
N = int(input())

w = []
app = [0] * N
vtoc = [ [] for i in range(N)]

for loop in range(N-1):

    cw = list(map(int,input().split())) 

    for i in range(1,cw[0]+1):
        cw[i] -= 1
        app[cw[i]] += 1
        vtoc[cw[i]].append(loop)

    w.append(cw[1:])

newv = [None] * (N-1)
tree = make_ST(N,(float("inf"),float("inf")))

for i in range(1,N):
    RMQ_update_point((app[i],i),i,tree)
for i in range(N-1):
    nmin,minind = RMQ_query(0,N,0,0,(len(tree)+1)//2,tree)
    for c in vtoc[minind]:
        if newv[c] == None:
            newv[c] = minind
            for tmpv in w[c]:
                if tmpv != 0:
                    tmpmin,minind2 = tree[(len(tree) - 1) // 2 + tmpv]
                    RMQ_update_point((tmpmin-1,minind2),minind2,tree)
            RMQ_update_point((float("inf"),minind),minind,tree)
            break
    else:
        #print (newv)
        print (-1)
        sys.exit()


#ansにそれぞれの集合からどれを取るかを入れればいい
#print (newv)
end = [False] * N
q = deque([0])
ans = [None] * (N-1)

while len(q) > 0:
    nv = q.popleft()
    for c in vtoc[nv]:
        if not end[newv[c]]:
            ans[c] = (nv+1,newv[c]+1)
            end[newv[c]] = True
            q.append(newv[c])
if None not in ans:
    for i in ans:
        print (*i)
else:
    print (-1)

"""
            

