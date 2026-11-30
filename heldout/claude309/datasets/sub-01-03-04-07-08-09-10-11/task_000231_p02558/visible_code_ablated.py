     input()
     input()
     input()
     input()   
     sys.stdin.readline()
     
        
   
  while len(ns) < rantime:
    
      ns.append(n)
   
   
  while len(r_query) < rantime:
    
      r_query.append(n_q)
   
sys.setrecursionlimit(1000000000)
mod = 10 ** 9 + 7
        """
        N:要素数
        root:各要素の親要素の番号を格納するリスト.
             ただし, root[x] < 0 ならその頂点が根で-root[x]が木の要素数.
        rank:ランク
        """
        
         
         
            
        """頂点xの根を見つける"""
             
            while self.root[x] >= 0:
                
             
        """x,yが属する木をunion"""
        
        
        [MASK]
        """xとyが同じグループに属するかどうか"""
         
        """頂点xが属する木のサイズを返す"""
        
        """xが属する木の要素を列挙"""
        
              
        """森の根を列挙"""
              
        """連結成分の数"""
         
        """{ルート要素: [そのグループに含まれる要素のリスト], ...}の辞書を返す"""
            
n, q = getNM()
uf = UnionFind(n)
for i in range(q):
    input()
        print(int(uf.same(u, v)))
        uf.union(u,v)