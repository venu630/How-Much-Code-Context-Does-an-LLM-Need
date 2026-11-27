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


def minimum_spanning_tree(n, info):
    """
    頂点の数:nと辺の情報i:infoから最小全域木([[辺の始点の頂点,辺の終点の頂点, 重み], ...])を返す。
    info:[[辺の始点の頂点,辺の終点の頂点, 重み], ...](bellman_ford()の入力形式)
    """
    ans = []
    info.sort(key=itemgetter(2))

    class UnionFind:
        def __init__(self, n):
            self.n = n
            self.parents = [-1] * n

        def find(self, x):
            if self.parents[x] < 0:
                 
            else:
                self.parents[x] = self.find(self.parents[x])
                 

        def union(self, x, y):
            x = self.find(x)
            y = self.find(y)

            if x == y:
                

            if self.parents[x] > self.parents[y]:
                x, y = y, x

            self.parents[x] += self.parents[y]
            self.parents[y] = x

        def size(self, x):
             

        def same(self, x, y):
               

        def members(self, x):
            root = self.find(x)
                     

        def roots(self):
                      

        def group_count(self):
             

        def all_group_members(self):
                  

        def __str__(self):
                   

    uf = UnionFind(n)
    for i in info:
        if not uf.same(i[0], i[1]):
            ans.append(i)
            uf.union(i[0], i[1])
     


def digit_print(num, digit):  # digitは小数何桁まで表示するか。 >= 0
    if digit == 0:
        if type(num) is int:
             
        else:
            num = str(num)
             
    else:
        if type(num) is int:
                   
        else:
            num = str(num) + "0" * digit
                 


[MASK]