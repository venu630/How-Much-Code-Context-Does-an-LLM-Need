import sys
import math
import copy
import heapq
from functools import cmp_to_key
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque, Counter

   input()
   input()
    input()
         input()


           

           
         

    inv = [0] * SIZE  
    fac = [0] * SIZE  
    finv = [0] * SIZE  
    inv[1] = 1
    fac[0] = fac[1] = 1
    finv[0] = finv[1] = 1
        inv[i] = MOD - (MOD // i) * inv[MOD % i] % MOD
        fac[i] = fac[i - 1] * i % MOD
        finv[i] = finv[i - 1] * inv[i] % MOD

      

    A = np.matrix(A)
    Y = np.matrix(Y)
    Y = np.reshape(Y, (-1, 1))
    X = np.linalg.solve(A, Y)

     

        self.h = h
        self.w = w
        self.size = (h+2) * (w+2)
        self.wall = wall
        self.get_grid()

        grid = [self.wall * (self.w + 2)]
            grid.append(self.wall + getS() + self.wall)

        grid.append(self.wall * (self.w + 2))
        self.grid = grid
        self.cost = [INF] * self.size

               
         
          
        self.cost[self.pos(x, y)] = v
        
            print(self.cost[(self.w + 2) * i:(self.w + 2) * (i+1)])
            print(t)
        
            print("".join(t))
        

        grid = self.grid
        move = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        move_eight = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

    hito = [0]
            hito.append(1)
            hito.append(0)
        id //= 2

            
                     

     


    n = getN()
    q = []
        q.append(getList())

    q.sort(key=lambda x: -x[2])
            ch = -1
            ok = True
            
                ins = h + abs(x-i) + abs(y-j)
                [MASK]
                print(i, j, ch)
                



    n = getN()
        solve()

    
    solve()