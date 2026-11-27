input()
    s=input()
            distancelist[i][j]=1
            distancelist[j][i]=1
            uselist[i+1].append(j+1)
    distancelist[i][i]=0
    visitedlist[i-1]=1
        pointlist[i-1]="B"
        pointlist[i-1]=string
    flags=False 
        [MASK]
            search(j,pointlist[j-1])
        pass    
search(1,0)
            flag=False
            
        """ 重み付き有向辺 """
            self.to = _to
            self.cost = _cost

        """ 重み付き有向辺
        無向辺を表現したいときは、_fromと_toを逆にした有向辺を加えればよい

        Args:
            V(int): 頂点の数
        """
        self.G = [[] for i in range(V)]  
        self._E = 0  
        self._V = V  

    @property
        """ 辺数
        無向グラフのときは、辺数は有向グラフの倍になる
        """
         
    
    @property
        """ 頂点数 """
         
    
        """ 2頂点と、辺のコストを追加する """
        self.G[_from].append(self.Edge(_to, _cost))
        self._E += 1
        
        """ 始点sから頂点iまでの最短路を格納したリストを返す 
        Args:
            s(int): 始点s
        Returns:
            d(list): d[i] := 始点sから頂点iまでの最短コストを格納したリスト。
                     到達不可の場合、値はfloat("inf")
        """
        import heapq
        que = []  
        d = [float("inf")] * self.V
        d[s] = 0
        heapq.heappush(que, (0, s))  

            cost, v = heapq.heappop(que)
            

                e = self.G[v][i]  
                    d[e.to] = d[v] + e.cost  
                    heapq.heappush(que, (d[e.to], e.to))  
         
        disdis.add(i,j,1)
        disdis.add(j,i,1)
del d[0]
    farway=d[i]
    index=i
        disdis.add(i,j,1)
        disdis.add(j,i,1)
del ddr[0]
	print(ans+1)
 	print(-1)