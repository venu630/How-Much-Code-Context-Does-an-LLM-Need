from collections import defaultdict
            # 辞書にないときの対応
                  
                 
          
          
          

    # 根を探す
             
            # 経路圧縮
            # 自分自身じゃない場合は、上にさかのぼって検索(再帰的に)
                         
                 #圧縮時にweightを更新(和)
                    #親の置き換え(圧縮)
             

    # 結合
          
          
        # 低い方を高い方につなげる(親のランクによる)
              
              
        
              

    ### 重み付き
        # print("unite",x,y,w,self.weight)
          
          
        # 低い方を高い方につなげる(親のランクによる)
        # if px == py: return 0
              
                   
              
                   
              
         

    # 判定
           
n = int(input())
Ps = list(map(int, input().split()))
      
      
     

           

fs = [[0]*n for i in range(n)]
      
          
          

ans = 0
mvs = [(1,0),(-1,0),(0,1),(0,-1)]

uf = UnionFind(n**2)

dists = [0] * (n**2+1)
      
      
visited = [False] * (n**2+1)

       
    # a = dists[uf.find(p)]
      
        [MASK]
      
print(ans)