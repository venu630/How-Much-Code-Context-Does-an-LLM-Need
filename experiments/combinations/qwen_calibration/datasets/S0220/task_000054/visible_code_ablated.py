# -*- coding: utf-8 -*-

import sys

 sys.stdin.readline()
       
           
               
   
 input()
  input()
           
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit(  )
INF = 10 ** 18
MOD = 10 ** 9 + 7

        

          
              

          
        G[fr].append([to, cap, cost, len(G[to])])
        G[to].append([fr, 0, , ])


          ;   
          

          
          
          

              
              
              

            [MASK]
                 

              ;   
                   
                  
              
                
              
                  
                  
                  
                  
         

    # 入力がスペース区切りかどうか
           input()
           input()
        
    # 余白の有無
          
          
        
          
              
     

N = INT()
write = build_grid(N, N, 0, int)
erase = build_grid(N, N, 0, int)
grid = build_grid(N, N, '', str, space=0)

# 負のコストを扱うのでベルマンフォード版の最小費用流を使う
mcf = MinCostFlow(N*2+2)
s = N * 2
t = N * 2 + 1
erasesm = 0
    mcf.add_edge(s, i, 1, 0)
    mcf.add_edge(, t, 1, 0)
            # 元々oの所は予め消したものとして、後で帳尻を合わせる
              
            mcf.add_edge(i, , 1, )
            mcf.add_edge(i, , 1, write[i][j])

res = erasesm + mcf.flow(s, t, N)
written = set()
    # fr(0~N-1)からto(N~N*2-1)を繋ぐ辺で、容量が0だったら使っているマスとみなせる
            written.add((fr, ))
            

ans = []
        # 元々が書き込み済で結果が未記入なら消す操作
            ans.append((, , 'erase'))
        # 元々が未記入で結果が書き込み済なら書く操作
            ans.append((, , 'write'))
print(res)
print(len(ans))
    print(i, j, s)