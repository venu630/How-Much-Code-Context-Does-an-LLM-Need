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



        self.table = [-1] * n
        self.size = [1] * n
        self.cycle = [0] * n
        self.group_num = n

        if self.table[x] < 0:
             
        else:
            self.table[x] = self.root(self.table[x])
             

           

         

        r1 = self.root(x)
        r2 = self.root(y)
        if r1 == r2:
            
        d1 = self.table[r1]
        d2 = self.table[r2]
        [MASK]
        self.group_num -= 1


         

        self.cycle[self.root(x)] += 1
        


n, h, w = LI()
uf = UnionFind(h + w)
ans = 0
rca = sorted(LIR(n), key=lambda x:x[2], reverse=True)
for r, c, a in rca:
    r -= 1; c -= 1
    if uf.is_same(r, h + c):
        if uf.get_cycle(r):
            
        else:
            uf.add_cycle(r)
            ans += a
    else:
        if uf.get_cycle(uf.root(r)) and uf.get_cycle(uf.root(h + c)):
            
        else:
            uf.unite(r, h + c)
            ans += a


print(ans)