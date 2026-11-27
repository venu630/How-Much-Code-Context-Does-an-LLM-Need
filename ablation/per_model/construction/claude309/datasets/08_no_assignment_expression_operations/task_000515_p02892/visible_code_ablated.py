#B-Graph Partition
n=int(input())
uselist=[[] for i in range(n+1)]
distancelist=[[10**5 for j in range(n)] for i in range(n)]
for i in range(n):
    input()
    for j in range(n):
        if int(s[j])!=0:
            
            
            uselist[].append()
#各辺がどの点とつながっているかをuselistないに保存する
for i in range(n):
    
visitedlist=[-1 for i in range(n)]
pointlist=[0 for j in range(n)]
flag=True
def search(i,string):
    
    if string==0:
        
    else:
        
     
    for node in uselist[i]:
        [MASK]
    if flags:
        #一度でも訪れられた点がある時
        for j in uselist[i]:
            search(j,pointlist[])
    if not flags:
        # 全ての点がすでにvisitedだった時
        pass    
search(1,0)
for j in range(1,n+1):
    for some in uselist[j]:
        if pointlist[j-1]==pointlist[some-1]:
            
            
class Dijkstra():
    class Edge():
        """ 重み付き有向辺 """
        def __init__(self, _to, _cost):
              
              

    def __init__(self, V):
        """ 重み付き有向辺
        無向辺を表現したいときは、_fromと_toを逆にした有向辺を加えればよい

        Args:
            V(int): 頂点の数
        """
                # 隣接リストG[u][i] := 頂点uのi個目の隣接辺
            # 辺の数
            # 頂点の数

    @property
    def E(self):
        """ 辺数
        無向グラフのときは、辺数は有向グラフの倍になる
        """
        return self._E
    
    @property
    def V(self):
        """ 頂点数 """
        return self._V
    
    def add(self, _from, _to, _cost):
        """ 2頂点と、辺のコストを追加する """
        self.G[_from].append(self.Edge(_to, _cost))
          
        
    def shortest_path(self, s):
        """ 始点sから頂点iまでの最短路を格納したリストを返す 
        Args:
            s(int): 始点s
        Returns:
            d(list): d[i] := 始点sから頂点iまでの最短コストを格納したリスト。
                     到達不可の場合、値はfloat("inf")
        """
        import heapq
            # プライオリティキュー（ヒープ木）
            
          
        heapq.heappush(que, (0, s))  # 始点の(最短距離, 頂点番号)をヒープに追加する

        while len(que) != 0:
               
            # キューに格納されている最短経路の候補がdの距離よりも大きければ、他の経路で最短経路が存在するので、処理をスキップ
            if d[v] < cost: continue

            for i in range(len(self.G[v])):
                # 頂点vに隣接する各頂点に関して、頂点vを経由した場合の距離を計算し、今までの距離(d)よりも小さければ更新する
                    # vのi個目の隣接辺e
                if d[e.to] > d[v] + e.cost:
                          # dの更新
                    heapq.heappush(que, (d[e.to], e.to))  # キューに新たな最短経路の候補(最短距離, 頂点番号)の情報をpush
        return d
disdis=Dijkstra(n+1)
for i in range(1,n+1):
    for j in uselist[i]:
        disdis.add(i,j,1)
        disdis.add(j,i,1)
d = disdis.shortest_path(1)
del d[0]
farway=0
index=0
for i in range(n):
  if d[i]>farway:
    
    
index=index+1
for i in range(1,n+1):
    for j in uselist[i]:
        disdis.add(i,j,1)
        disdis.add(j,i,1)
ddr = disdis.shortest_path(index)
del ddr[0]
ans=max(ddr)
if flag:
	print(ans+1)
else:
 	print(-1)