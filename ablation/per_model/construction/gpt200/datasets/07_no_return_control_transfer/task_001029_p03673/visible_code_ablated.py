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

n = I()
a = RI()

ls = []
for i in range(n):
    if i%2==1:
        ls.append(a[i])
    else:
        ls.insert(0,a[i])

# print(ls)

if n%2==1:
    myoutput(ls)
else:
    ls.reverse()
    myoutput(ls)