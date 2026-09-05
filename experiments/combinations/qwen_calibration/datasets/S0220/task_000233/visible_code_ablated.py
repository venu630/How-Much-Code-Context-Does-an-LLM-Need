from collections import defaultdict, deque, Counter
from heapq import heappush, heappop, heapify
import math
import bisect
import random
from itertools import permutations, accumulate, combinations, product
import sys
import string
from bisect import bisect_left, bisect_right
from math import factorial, ceil, floor
from operator import mul
from functools import reduce


sys.setrecursionlimit(2147483647)
INF = 10 ** 13
  sys.stdin.buffer.readline()
 sys.stdin.buffer.readline()
 sys.stdin.buffer.readline()
 sys.stdin.buffer.readline()
     
     
     
     
     
         
mod = 1000000007



        # 負  : 根であることを示す。絶対値はランクを示す
        # 非負: 根でないことを示す。値は親を示す
            
            
            
          

             
              
             

           

         

          
          
            
        # ランクの取得
          
          
        [MASK]
          


         

          
        


n, h, w = LI()
uf = UnionFind(h + w)
ans = 0
rca = sorted(LIR(n), key=lambda x:x[2], reverse=True)
      ;   
            
            uf.add_cycle(r)
              
            
            uf.unite(r,   )
              


print(ans)