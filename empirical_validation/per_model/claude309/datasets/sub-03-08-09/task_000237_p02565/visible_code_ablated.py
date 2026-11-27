              
            
        for e in edges:
                

        for i in range(1, n + 1):
                

            
        for e in edges:
              
              


          
          

        return self.__n

        assert           
        self.__edges.append([s, t])

           
            
          
            
            
            
            
        for root in range(self.__n):
            if order[root] == -1:
                   
                while stack:
                      
                    if order[v] == -1:
                        visited.append(v)
                            
                          
                        for i in range(g.start[v], g.start[v + 1]):
                              
                            if order[t] == -1:
                                   
                                  
                            else:
                                   

                    else:
                        if low[v] == order[v]:
                            while True:
                                  
                                  
                                  
                                if u == v:
                                    break

                              

                        if parent[v] != -1:
                               

        for i, x in enumerate(ids):
                  

        return group_num, ids

        """
        強連結成分のリストを返す。この時、リストはトポロジカルソートされている
        [[強連結成分のリスト], [強連結成分のリスト], ...]
        """
           
            
        for x in ids:
              

              
        for i, x in enumerate(ids):
            groups[x].append(i)

        return groups


          
          
          

        self.scc.add_edge(   ,   )
        self.scc.add_edge(   ,   )

        """
        条件を足す割当が存在するかどうかを判定する。割当が存在するならばtrue、そうでないならfalseを返す。
        """
           
        for i in range(self.n):
            if ids[2*i] == ids[2*i + 1]: return False
                
        return True

        """
        最後に呼んだ satisfiable の、クローズを満たす割当を返す。
        """
        return self.res




import sys
input = sys.stdin.buffer.readline

N, D = map(int, input().split())
XY = []
for _ in range(N):
        input()
    XY.append((X, Y))
ts = TwoSAT(N)
[MASK]

if ts.satisfiable():
    print('Yes')
    print('\n'.join(map(str, (xy[r] for r, xy in zip(ts.result(), XY)))))
else:
    print('No')