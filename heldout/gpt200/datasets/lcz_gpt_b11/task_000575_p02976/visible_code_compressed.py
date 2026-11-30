# -*- coding: utf-8 -*-
import sys;
import string;
sys.setrecursionlimit(20000) # 再起呼び出しの最大数をセット

import copy
import math
import itertools

from functools import lru_cache
#@lru_cache(maxsize = None)

PPP = 1000000007

# 整数の入力
#n = int(input())

# スペース区切りの整数の入力
#a = [int(x) for x in input().split()]
#print("a", a, file=sys.stderr)
n, m = map(int, input().split())
print("", n, m, file=sys.stderr)
#p, q, r = map(int, input().split())
#s = [int(x) for x in input().split()]
#t = [int(x) for x in input().split()]

# 改行区切りの整数の入力
a = dict()
[MASK]
#  a.append([int(x) for x in input().split()])
#p = [int(x) for x in input().split()]
#a.sort()
#print(a, file=sys.stderr)

# 文字列の入力
#s = input()

# 出力
#print("{} {}".format(a+b+c, s))
#a.sort()
#print(set(a), file=sys.stderr)
#print(len(set(a)))

#cache = dict()

import re
import fractions



def lcm(x, y):
    return (x * y) // fractions.gcd(x, y)


 
def doit(a):

  if m % 2 == 1:
    print(-1)

    return
 
  """
  aa = dict()

  # ... 

    start = list(a.keys())[0]
 
  while len(a) > 0:
    #print(a[start])
 

    xxx = a[start].pop(0)
    if len(a[start]) == 0:
      del a[start]
    a[xxx].remove(start)
    if len(a[xxx]) == 0:
      del a[xxx]
    print(xxx, start)
 
    yyy = a[xxx].pop(0)
    if len(a[xxx]) == 0:
      del a[xxx]
    a[yyy].remove(xxx)
    if len(a[yyy]) == 0:
      del a[yyy]
    print(xxx, yyy)
    

  # ... 
