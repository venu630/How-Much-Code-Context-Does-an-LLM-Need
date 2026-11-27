import math
import fractions
import sys
import bisect
import heapq  
import collections
from collections import Counter
from collections import deque
import pprint
import itertools

sr = lambda: input()
ir = lambda: int(sr())
lr = lambda: list(map(int, sr().split()))

"""nを素因数分解"""
"""2以上の整数n => [[素因数, 指数], ...]の2次元リスト"""


      
      
    if n == 1:
        return arr

    for i in range(2, int(-(-n ** 0.5 // 1)) + 1):
        if temp % i == 0:
              
            while temp % i == 0:
                  
                  
            arr.append([i, cnt])

    if temp != 1:
        arr.append([temp, 1])

    if arr == []:
        arr.append([n, 1])

    return arr


      
    while n:
        if n & 1:
                
          
            
    return x % mod


    if n == 0:
        return 1
      
        
    while (tmp >= l):
              
          
    return a

          
            

        if self.parents[x] < 0:
            return x
        else:
              
            return self.parents[x]

          
          

        if x == y:
            return

        if self.parents[x] > self.parents[y]:
                

          
          

        return -self.parents[self.find(x)]

        return self.find(x) == self.find(y)

          
        return [i for i in range(self.n) if self.find(i) == root]

        return [i for i, x in enumerate(self.parents) if x < 0]

        return len(self.roots())

        return {r: self.members(r) for r in self.roots()}

        return '\n'.join('{}: {}'.format(r, self.members(r)) for r in self.roots())

      
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append()

    divisors.sort()
    return divisors


inf = 10 ** 18
mod = 10 ** 9 + 7

h,w = lr()
a = [sr() for i in range(h)]
count = 0
for i in range(h):
    for j in range(w):
        if a[i][j] == '#':
            
      
      
    [MASK]
    return ret
if dfs()==count:
    print('Possible')
else:
    print('Impossible')