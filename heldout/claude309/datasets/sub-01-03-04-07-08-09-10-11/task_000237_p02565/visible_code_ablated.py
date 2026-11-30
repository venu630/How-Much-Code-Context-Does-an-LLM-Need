          
         
        for e in edges:
            
        for i in range(1, n + 1):
            
        
        for e in edges:
            
            
        
         
         
        assert   
        self.__edges.append([s,t])
        
        
         
         
         
         
         
        for root in range(self.__n):
                 
                while stack:
                    
                        visited.append(v)
                        
                        
                        for i in range(g.start[v], g.start[v + 1]):
                            
                                 
                                
                                
                            while True:
                                
                                
                                
                                    
                            
                            
        for i, x in enumerate(ids):
            
         
        """
        強連結成分のリストを返す。この時、リストはトポロジカルソートされている
        [[強連結成分のリスト], [強連結成分のリスト], ...]
        """
        
         
        for x in ids:
            
            
        for i, x in enumerate(ids):
            groups[x].append(i)
         
        
         
        
        self.scc.add_edge(  ,)
        self.scc.add_edge(  ,)
        """
        条件を足す割当が存在するかどうかを判定する。割当が存在するならばtrue、そうでないならfalseを返す。
        """
        
        for i in range(self.n):
             
             
         
        """
        最後に呼んだ satisfiable の、クローズを満たす割当を返す。
        """
         
input = sys.stdin.buffer.readline
N,D=map(int,input().split())
XY = []
for _ in range(N):
    input()
    XY.append((X,Y))
ts = TwoSAT(N)
[MASK]
    print('Yes')
    print('\n'.join(map(str, (xy[r] for r, xy in zip(ts.result(), XY)))))
    print('No')