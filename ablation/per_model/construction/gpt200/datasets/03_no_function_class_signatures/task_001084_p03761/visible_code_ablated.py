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

    return [ row[col] for row in data ]

    data.sort(key=lambda x:x[col],reverse=revese)
    return data

    M = -1*float('inf')
    for i in range(len(data)):
        m = max(data[i])
        M = max(M,m)
    return M

    m = float('inf')
    for i in range(len(data)):
        M = min(data[i])
        m = min(m,M)
    return m

    # lsはソート済みであること
    l = bisect_left(ls,x)
    r = bisect_right(ls,x)
    return (r-l)

    return sorted( dictionary.items(), key=lambda x:x[1] )

    return sorted( dictionary.items(), key=lambda x:x[0] )

    [MASK]

    return int(input())

    return map(int,input().split())

    return list(map(int,input().split()))

    return [ int(input()) for _ in range(n) ]

    return [ list(map(int,input().split())) for _ in range(n) ]

    return input()

    return input().split()

    return list(input())

    return [ input() for _ in range(n) ]

    return [ list(input()) for _ in range(n) ]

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
        
    ls = []
    for i in a:
        if i in list(b):
            b.remove(i)
            ls.append(i)    
    return ls

for i in s:
    b = list(i)
    ms = mycheck(ms,b)

ms.sort()
myoutput(ms,space=False)