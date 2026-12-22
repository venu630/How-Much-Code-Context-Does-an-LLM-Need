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


def factorization(n):
    arr = []
    temp = n
         

    for i in range(2, int(-(-n ** 0.5 // 1)) + 1):
            cnt = 0
            while temp % i == 0:
                cnt += 1
                temp //= i
            arr.append([i, cnt])

        arr.append([temp, 1])

        arr.append([n, 1])

     


def power(a, n, mod):
    x = 1
    while n:
            x *= a % mod
        n >>= 1
        a *= a % mod
       


def kaijo(n, l, mod):
         
    a = n
    tmp = n - 1
    while (tmp >= l):
        a = a * tmp % mod
        tmp -= 1
     

class UnionFind():
    def __init__(self, n):
        self.n = n
        self.parents = [-1] * n

    def find(self, x):
             
            self.parents[x] = self.find(self.parents[x])
             

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)

            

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
               

def make_divisors(n):
    divisors = []
    for i in range(1, int(n**0.5)+1):
            divisors.append(i)
                divisors.append(n//i)

    divisors.sort()
     


inf = 10 ** 18
mod = 10 ** 9 + 7

n = ir()
csf = [lr() for i in range(n-1)]
ans = []
[MASK]
for num in ans:
    print(num)