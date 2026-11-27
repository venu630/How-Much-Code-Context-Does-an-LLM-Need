#高速化heapqダイクストラ

from collections import *
from heapq import*
import sys
input=lambda:sys.stdin.readline()

class UNION_FIND(object):
    def __init__(self,n):
        #親の番号を格納する。親だった場合は-(その集合のサイズ)
        #作るときはParentの値を全て-1にする
        #こうすると全てバラバラになる
        self.parent=[-1]*(n+1)
        
    def root(self,x):
        #Aがどのグループに属しているか調べる
        if self.parent[x]<0:
            return x
        else:
            self.parent[x]=self.root(self.parent[x])  #親を再帰で探知 再帰は最後に上のifにひっかかる
            return self.parent[x]
 
    def size(self,x):
        #自分のいるグループの頂点数を調べる
        return -self.parent[self.root(x)]   #親をとってきたい
    
    def issame(self, x, y): #issame(x,y): xとyが同じグループにあるならTrue
        return self.root(x) == self.root(y)
        
    def union(self,x,y):
        #AとBをくっ付ける
        #AとBを直接つなぐのではなく、root(A)にroot(B)をくっつける
        #print(self.parent)
        x=self.root(x)
        y=self.root(y)
        #print(x,y)
        if x==y:   #すでにくっついてるからくっ付けない
            return False
            
        #大きい方(A)に小さいほう(B)をくっ付けたい
        #大小が逆だったらひっくり返しちゃう。
        if self.size(x)<self.size(y):
            x,y=y,x
        self.parent[x]+=self.parent[y]  #Aのサイズを更新する
        self.parent[y]=x   #Bの親をAに変更する
        return True
        
def DIJKSTRA(point,d):
    cost      = [float("inf")]*(n+1)
    preference= [None]*(n+1)#最適路のこと
    Q         = set(d.keys())  #頂点のリスト
    cost[point]=0  #開始地点のコストをゼロとする（当たり前
    while Q:
        prefnd=min(Q, key=lambda c:cost[c]) #最適な点探し
        Q.remove(prefnd)  #最適だった点を削除
        for p,c in d[prefnd]:  #次の点とそこまでのコスト
            temp=cost[prefnd]+c  #スタートからそこまでのコストを計算
            if temp<cost[p]:   #計算してみたコストがそこに行くまでの最小値ならば
                cost[p]=temp #最小値更新
                preference[p]=prefnd
    return preference,cost  #点のつながりとコスト例 1から１に０ １から２に１ １から３に２

n=int(input())
d=defaultdict(list)

l=[]
for i in range(n-1):
    a,b=map(int,input().split())
    d[a].append([b,1])
    d[b].append([a,1])
    l.append((a,b))

x,y=DIJKSTRA(n,d)
if x[1]!=n:
    point=1
    pre=[1]
#    print(x,y)
    while point!=n:
        pre.append(x[point])
        point=x[x[point]]
    pre.append(point)
else:
    pre=[1,n]


path = []
current = 1
while current != n:
    path.append(current)
    current = x[current]
path.append(n)

mid = (len(path) - 1) // 2
separator = path[mid]




parent_in_path = path[mid-1]
child_in_path = path[mid+1] if mid+1 < len(path) else None


fennec_count = 0
visited = [False] * (n + 1)
queue = deque([1])
visited[1] = True
while queue:
    node = queue.popleft()
    fennec_count += 1
    for neighbor, _ in d[node]:
        if node == separator and neighbor == child_in_path:
            continue
        if not visited[neighbor]:
            visited[neighbor] = True
            queue.append(neighbor)

snuke_count = 0
visited = [False] * (n + 1)
queue = deque([n])
visited[n] = True
while queue:
    node = queue.popleft()
    snuke_count += 1
    for neighbor, _ in d[node]:
        if node == separator and neighbor == parent_in_path:
            continue
        if not visited[neighbor]:
            visited[neighbor] = True
            queue.append(neighbor)

if fennec_count > snuke_count:
    print("Fennec")
else:
    print("Snuke")
u=UNION_FIND(n+1)
for k,v in l:
    u.union(k,v)
if u.size(1)>u.size(n):
    print("Fennec")
else:
    print("Snuke")
