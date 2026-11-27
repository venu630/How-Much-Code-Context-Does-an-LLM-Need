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
for _ in range(m):
    u, v = map(int, input().split())
    if u not in a:
        a[u] = []
    if v not in a:
        a[v] = []
    a[u].append(v)
    a[v].append(u)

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
  for x in a:
    print("xa", x, file=sys.stderr)
    if not x[0] in aa:
      aa[x[0]] = 0
    aa[x[0]] += 1
    if not x[1] in aa:
      aa[x[1]] = 0
    aa[x[1]] += 1
  print(aa, file=sys.stderr)
  """

  odds = 0
  oddkeys = []
  for k, v in a.items():
    #print("v", v, file=sys.stderr)
    if len(v) % 2 == 1:
      odds += 1
      if odds > 2:
        print(-1)
        return
      oddkeys.append(k)
  #print("oddkeys", oddkeys, file=sys.stderr)

  if len(oddkeys) > 0:
    start = oddkeys[0]
  else:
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
    
    if yyy in a:
      start = yyy
    elif len(a) > 0:
      start = list(a.keys())[0]
      print("start", start)
    else:
      #print("beak")
      break
  
  
def yn():
  if doit():
    return "Yes"
  else:
    return "No"

doit(a)
#print(doit([0] * 4))
#doit(s)
#print(doit())
#try:
#  doit(a)
#  print(doit())
#  print(yn())
#except Exception as e:
#  print("Exception", e, file=sys.stderr)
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
  for x in a:
    print("xa", x, file=sys.stderr)
    if not x[0] in aa:
      aa[x[0]] = 0
    aa[x[0]] += 1
    if not x[1] in aa:
      aa[x[1]] = 0
    aa[x[1]] += 1
  print(aa, file=sys.stderr)
  """

  odds = 0
  oddkeys = []
  for k, v in a.items():
    #print("v", v, file=sys.stderr)
    if len(v) % 2 == 1:
      odds += 1
      if odds > 2:
        print(-1)
        return
      oddkeys.append(k)
  #print("oddkeys", oddkeys, file=sys.stderr)

  if len(oddkeys) > 0:
    start = oddkeys[0]
  else:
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
    
    if yyy in a:
      start = yyy
    elif len(a) > 0:
      start = list(a.keys())[0]
      print("start", start)
    else:
      #print("beak")
      break
  
  
def yn():
  if doit():
    return "Yes"
  else:
    return "No"

doit(a)
#print(doit([0] * 4))
#doit(s)
#print(doit())
#try:
#  doit(a)
#  print(doit())
#  print(yn())
#except Exception as e:
#  print("Exception", e, file=sys.stderr)
