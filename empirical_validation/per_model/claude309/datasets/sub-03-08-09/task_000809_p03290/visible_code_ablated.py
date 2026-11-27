from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
import itertools
sys.setrecursionlimit()
stdin = sys.stdin
return list(map(int, stdin.readline().split()))
return list(map(float, stdin.readline().split()))
return list(map(lambda x: int(x)-1, stdin.readline().split()))
return int(stdin.readline())
return float(stdin.readline())
return list(map(list, stdin.readline().split()))
return list(stdin.readline().rstrip())
return [II() for _ in range(n)]
return [LI() for _ in range(n)]
return [IF() for _ in range(n)]
return [LI() for _ in range(n)]
return [LI_() for _ in range(n)]
return [S() for _ in range(n)]
return [LS() for _ in range(n)]
mod = 1000000007

    return

    return

       
      
      
        
    for toku in tokumono:
          
          
        for i in range(len(toku)):
            if toku[i] == 1:
                  
                          
        for k in range(len(toku) - 1, -1, -1):
            [MASK]

        

    print(ans)
            

    return

       
        if x == 1 and n > 0:
            return 0 
        elif x < 2 ** (n + 1) - 1:
            return dfs(n - 1, x - 1)
        elif x == 2 ** (n + 1) - 1:
            return 2 ** n 
        elif x == 2 ** (n + 2) - 3:
            return 2 ** (n + 1) - 1
        else:
            return dfs(n - 1, x - 2 ** (n + 1) + 1) + 2 ** n 
       
    print(a)
        
    return


    return

    return

    return

    return

if __name__ == '__main__':
    C()