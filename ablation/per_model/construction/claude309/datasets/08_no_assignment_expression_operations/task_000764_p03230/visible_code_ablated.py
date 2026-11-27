from collections import deque
from heapq import heapify,heappop,heappush,heappushpop
from copy import copy,deepcopy
from itertools import product,permutations,combinations,combinations_with_replacement
from collections import defaultdict,Counter
from bisect import bisect_left,bisect_right
from math import sqrt,gcd,ceil,floor,factorial
# from fractions import gcd
from functools import reduce
from pprint import pprint
from statistics import mean,median,mode
import sys
sys.setrecursionlimit(  )

INF = float("inf")

def mycol(data,col):
    return [ row[col] for row in data ]

def mysort(data,col,reverse_flag):
    data.sort(key=lambda x:x[col],reverse=reverse_flag)
    return data

def mymax(data):
      
    for i in range(len(data)):
          
          
    return M

def mymin(data):
      
    for i in range(len(data)):
          
          
    return m

def mycount(ls,x):
    # lsはソート済みであること
      
      
    return (r-l)

def myoutput(ls,space=True):
    [MASK]

def I():
    return int(input())

def MI():
    return map(int,input().split())

def RI():
    return list(map(int,input().split()))

def CI(n):
    return [ int(input()) for _ in range(n) ]

def LI(n):
    return [ list(map(int,input().split())) for _ in range(n) ]

def S():
    return input()

def MS():
    return input().split()

def RS():
    return list(input())

def CS(n):
    return [ input() for _ in range(n) ]

def LS(n):
    return [ list(input()) for _ in range(n) ]

# ddict = defaultdict(lambda: 0)
# ddict = defaultdict(lambda: 1)
# ddict = defaultdict(lambda: int())
# ddict = defaultdict(lambda: list())
# ddict = defaultdict(lambda: float())

n = I()

a = floor(sqrt(n*2))
b = a + 1

if a*b==n*2:
    print("Yes")
    print(b)
            
    for i in range(1,a+1):
          
          
    # pprint(d)
      
    for i in range(b):
        for j in range(a):
            if d[i][j]==0:
                  
                  
                  
    # pprint(d)
    for i in range(b):
        print(a,end=" ")
        myoutput(d[i],space=True)
else:
    print("No")