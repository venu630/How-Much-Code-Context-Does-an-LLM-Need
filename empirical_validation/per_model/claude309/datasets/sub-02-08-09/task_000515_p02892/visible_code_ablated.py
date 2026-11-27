input()
for i in range(n):
    input()
    for j in range(n):
        if int(s[j])!=0:
            
            
            uselist[].append()
for i in range(n):
    
def search(i,string):
    
    if string==0:
        
    else:
        
     
    for node in uselist[i]:
        [MASK]
    if flags:
        for j in uselist[i]:
            search(j,pointlist[])
    if not flags:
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
            
            
          
        heapq.heappush(que, (0, s))  

        while len(que) != 0:
               
            if d[v] < cost: continue

            for i in range(len(self.G[v])):
                    
                if d[e.to] > d[v] + e.cost:
                          
                    heapq.heappush(que, (d[e.to], e.to))  
        return d
for i in range(1,n+1):
    for j in uselist[i]:
        disdis.add(i,j,1)
        disdis.add(j,i,1)
del d[0]
for i in range(n):
  if d[i]>farway:
    
    
for i in range(1,n+1):
    for j in uselist[i]:
        disdis.add(i,j,1)
        disdis.add(j,i,1)
del ddr[0]
if flag:
	print(ans+1)
else:
 	print(-1)