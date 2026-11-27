     input()
      input()
      input()
     input()    
     sys.stdin.readline()
      
          
  ns = []
  while len(ns) < rantime:
    n = random.randint(ran1, ran2)
    if not n in ns:
      ns.append(n)
   

  r_query = []
  while len(r_query) < rantime:
    n_q = rand_ints_nodup(ran1, ran2, 2)
    if not n_q in r_query:
      r_query.append(n_q)
   

from collections import defaultdict, deque, Counter
from sys import exit
from decimal import *
from heapq import heapify, heappop, heappush
import math
import random
import string
from copy import deepcopy
from itertools import combinations, permutations, product
from operator import mul, itemgetter
from functools import reduce
from bisect import bisect_left, bisect_right

import sys
sys.setrecursionlimit(1000000000)
mod = 10 ** 9 + 7


        """
        N:要素数
        root:各要素の親要素の番号を格納するリスト.
             ただし, root[x] < 0 ならその頂点が根で-root[x]が木の要素数.
        rank:ランク
        """
        self.N = N
        self.root = [-1] * N
        self.rank = [0] * N

               

        """頂点xの根を見つける"""
        if self.root[x] < 0:
             
        else:
            while self.root[x] >= 0:
                x = self.root[x]
             

        """x,yが属する木をunion"""
        x = self.find(x)
        y = self.find(y)
        [MASK]

        """xとyが同じグループに属するかどうか"""
           

        """頂点xが属する木のサイズを返す"""
          

        """xが属する木の要素を列挙"""
        _root = self.find(x)
                 

        """森の根を列挙"""
                  

        """連結成分の数"""
         

        """{ルート要素: [そのグループに含まれる要素のリスト], ...}の辞書を返す"""
              

n, q = getNM()

uf = UnionFind(n)
for i in range(q):
    t, u, v = map(int, input().split())
    if t:
        print(int(uf.same(u, v)))
    else:
        uf.union(u, v)