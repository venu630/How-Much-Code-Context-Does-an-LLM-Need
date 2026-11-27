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
return list(map(int, sys.stdin.buffer.readline().split()))
return int(sys.stdin.buffer.readline())
return sys.stdin.buffer.readline().rstrip().decode('utf-8').split()
return sys.stdin.buffer.readline().rstrip().decode('utf-8')
return [I() for i in range(n)]
return [LI() for i in range(n)]
return [S() for i in range(n)]
return [LS() for i in range(n)]
return [list(S()) for i in range(n)]
return [[int(j) for j in list(S())] for i in range(n)]
mod = 1000000007



            
            
            
          

        if self.table[x] < 0:
            return x
        else:
              
            return self.table[x]

        return self.root(x) == self.root(y)

        return self.size[self.root(x)]

          
          
        if r1 == r2:
            return
          
          
        [MASK]
          


        return self.cycle[self.root(x)]

          
        return


n, h, w = LI()
uf = UnionFind(h + w)
ans = 0
rca = sorted(LIR(n), key=lambda x:x[2], reverse=True)
for r, c, a in rca:
      ;   
    if uf.is_same(r, h + c):
        if uf.get_cycle(r):
            continue
        else:
            uf.add_cycle(r)
              
    else:
        if uf.get_cycle(uf.root(r)) and uf.get_cycle(uf.root(h + c)):
            continue
        else:
            uf.unite(r,   )
              


print(ans)