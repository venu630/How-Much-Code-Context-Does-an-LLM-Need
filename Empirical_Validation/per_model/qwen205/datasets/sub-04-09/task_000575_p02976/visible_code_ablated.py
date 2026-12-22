import sys;
import string;
sys.setrecursionlimit(20000) 

import copy
import math
import itertools

from functools import lru_cache

PPP = 1000000007


n, m = map(int, input().split())
print("", n, m, file=sys.stderr)

a = dict()
[MASK]




import re
import fractions

def lcm(x, y):
    return (x * y) // fractions.gcd(x, y)

def doit(a):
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
      odds += 1
        print(-1)
        return
      oddkeys.append(k)

    start = oddkeys[0]
    start = list(a.keys())[0]

  while len(a) > 0:

    xxx = a[start].pop(0)
      del a[start]
    a[xxx].remove(start)
      del a[xxx]
    print(xxx, start)

    yyy = a[xxx].pop(0)
      del a[xxx]
    a[yyy].remove(xxx)
      del a[yyy]
    print(xxx, yyy)
    
      start = yyy
      start = list(a.keys())[0]
      print("start", start)
      break
  
  
def yn():
    return "Yes"
    return "No"

doit(a)
