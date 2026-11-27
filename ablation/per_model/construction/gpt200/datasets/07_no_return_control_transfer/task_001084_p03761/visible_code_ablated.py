from collections import deque,defaultdict,Counter
from heapq import heapify,heappop,heappush,heappushpop
from copy import copy,deepcopy
from itertools import product,permutations,combinations,combinations_with_replacement
from bisect import bisect_left,bisect_right
from math import sqrt,gcd,ceil,floor,factorial
# from fractions import gcd
from functools import reduce
from pprint import pprint
from statistics import mean,median,mode
import sys
sys.setrecursionlimit(10 ** 6)

INF = float('inf')

def mycol(data,col):
           

def mysort(data,col,reverse=False):
    data.sort(key=lambda x:x[col],reverse=revese)
     

def mymax(data):
    M = -1*float('inf')
    for i in range(len(data)):
        m = max(data[i])
        M = max(M,m)
     

def mymin(data):
    m = float('inf')
    for i in range(len(data)):
        M = min(data[i])
        m = min(m,M)
     

def mycount(ls,x):
    # lsはソート済みであること
    l = bisect_left(ls,x)
    r = bisect_right(ls,x)
     

def mydictvaluesort(dictionary):
         

def mydictkeysort(dictionary):
         

def myoutput(ls,space=True):
    [MASK]

def I():
     input()

def MI():
     input()

def RI():
     input()

def CI(n):
      input()     

def LI(n):
      input()     

def S():
     input()

def MS():
     input()

def RS():
     input()

def CS(n):
      input()     

def LS(n):
      input()     

# ddict = defaultdict(lambda: 0)
# ddict = defaultdict(lambda: 1)
# ddict = defaultdict(lambda: int())
# ddict = defaultdict(lambda: list())
# ddict = defaultdict(lambda: float())

mod = 10**9 + 7

n = I()
s = CS(n)

# print(s)

m = INF
for i in s:
    if m>len(i):
        m = len(i)
        ms = i
ms = list(ms)
        
def mycheck(a,b):
    ls = []
    for i in a:
        if i in list(b):
            b.remove(i)
            ls.append(i)    
     

for i in s:
    b = list(i)
    ms = mycheck(ms,b)

ms.sort()
myoutput(ms,space=False)