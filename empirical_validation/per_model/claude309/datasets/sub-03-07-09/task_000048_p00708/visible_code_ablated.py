import sys
import math
import string
import fractions
import random
from operator import itemgetter
import itertools
from collections import deque
import copy
import heapq
import bisect

MOD = 10 ** 9 + 7
INF = float('inf')
input = lambda: sys.stdin.readline().strip()


    """
    頂点の数:nと辺の情報i:infoから最小全域木([[辺の始点の頂点,辺の終点の頂点, 重み], ...])を返す。
    info:[[辺の始点の頂点,辺の終点の頂点, 重み], ...](bellman_ford()の入力形式)
    """
    ans = []
    info.sort(key=itemgetter(2))

            self.n = n
            self.parents = [-1] * n

            if self.parents[x] < 0:
                 
            else:
                self.parents[x] = self.find(self.parents[x])
                 

            x = self.find(x)
            y = self.find(y)

            if x == y:
                

            if self.parents[x] > self.parents[y]:
                x, y = y, x

            self.parents[x] += self.parents[y]
            self.parents[y] = x

             

               

            root = self.find(x)
                     

                      

             

                  

                   

    uf = UnionFind(n)
    for i in info:
        if not uf.same(i[0], i[1]):
            ans.append(i)
            uf.union(i[0], i[1])
     



    if digit == 0:
        if type(num) is int:
             
        else:
            num = str(num)
             
    else:
        if type(num) is int:
                   
        else:
            num = str(num) + "0" * digit
                 


[MASK]