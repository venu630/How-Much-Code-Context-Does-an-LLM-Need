from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
import itertools
sys.setrecursionlimit(10**5)
  stdin.readline()
  stdin.readline()
    stdin.readline()
 stdin.readline()
 stdin.readline()
  stdin.readline()
 stdin.readline()
     
     
     
     
     
     
     

    

    

    d, g = LI()
    pc = LIR(d)
    ans = float("INF")
    tokumono = list(itertools.product((0, 1), repeat=d))
    for toku in tokumono:
        ansa = 0
        ansb = 0
        for i in range(len(toku)):
                ansa += pc[i][0]
                ansb += pc[i][0] * (i + 1) * 100 + pc[i][1]
        for k in range(len(toku) - 1, -1, -1):
            [MASK]

        

    print(ans)
            

    

    N, X = LI()
              
                  
                
                   
                             
    a = dfs(N, X)
    print(a)
        
    


    

    

    

    

    C()