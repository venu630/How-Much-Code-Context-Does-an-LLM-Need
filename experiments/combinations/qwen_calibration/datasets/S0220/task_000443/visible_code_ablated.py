import sys
import math
import copy
from heapq import heappush, heappop, heapify
from functools import cmp_to_key
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque, Counter
# sys.setrecursionlimit(1000000)

# input aliases
input = sys.stdin.readline
getS = lambda: input().strip()
getN = lambda: int(input())
getList = lambda: list(map(int, input().split()))
getZList = lambda: [int(x) - 1 for x in input().split()]

INF = float("inf")
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)

           

           
         

          # inv[j] = j^{-1} mod MOD
          # fac[j] = j! mod MOD
          # finv[j] = (j!)^{-1} mod MOD
      
        
        
                    
                
                

      

    # example 2x + y = 3, x + 3y = 4
    # A = [[2,1], [1,3]])
    # Y = [[3],[4]] または [3,4]
      
      
        
       

    # [1.0, 1.0]
     

    # 2次元座標 -> 1次元
          
          
            
          
        self.get_grid()
        self.init_cost()

              
            grid.append(    )

        grid.append(    )
          
            

        # 壁も含めて0-indexed 元々の座標だけ考えると1-indexed
               
         
          
           
        
            print(self.cost[(self.w + 2) * i:(self.w + 2) * (i+1)])
            print(t)
        
            print("".join(t))
        

          
           
                 
          
                    warp.append((i, j))
        # print(warp)
          
          
        self.set(start[1], start[0], 0)
        d.append((0, cx, cy))
            # print(len(d), len(wd))
                    
                    
            # print(cc, cx, cy)
                

                        
                    
                    self.set(nx, ny, cc)
                    d.append((cc, nx, ny))

                        
                    
                    
                    self.set(nx, ny,   )
                    wd.append((  , nx, ny))
        # print(warp)
        # self.show()
        # self.showsomejoin(self.grid)
           
            print(-1)
            
            print(ans)
            

      
      
      

          
          
      
      
      
      
    [MASK]

                print(0)
                
                print(0)
                
              
           

      
              
              

    print(a)

      
        solve()

    
    # main()
    solve()