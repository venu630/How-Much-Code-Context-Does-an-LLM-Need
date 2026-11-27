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