from collections import deque
from heapq import heapify,heappop,heappush,heappushpop
from copy import copy,deepcopy
from itertools import product,permutations,combinations,combinations_with_replacement
from collections import defaultdict,Counter
from bisect import bisect_left,bisect_right
from math import sqrt,gcd,ceil,floor,factorial
from functools import reduce
from pprint import pprint
from statistics import mean,median,mode
import sys
sys.setrecursionlimit(10 ** 6)

INF = float("inf")

    return [ row[col] for row in data ]

    data.sort(key=lambda x:x[col],reverse=reverse_flag)
    return data

    M = -1*float("inf")
    for i in range(len(data)):
        m = max(data[i])
        M = max(M,m)
    return M

    m = float("inf")
    for i in range(len(data)):
        M = min(data[i])
        m = min(m,M)
    return m

    l = bisect_left(ls,x)
    r = bisect_right(ls,x)
    return (r-l)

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


n = I()

a = floor(sqrt(n*2))
b = a + 1

if a*b==n*2:
    print("Yes")
    print(b)
    d = [ [0]*a for _ in range(b) ]
    for i in range(1,a+1):
        d[i-1][i-1] = i
        d[i][i-1] = i
    c = b
    for i in range(b):
        for j in range(a):
            if d[i][j]==0:
                d[i][j] = c
                d[j+1][i] = c
                c += 1
    for i in range(b):
        print(a,end=" ")
        myoutput(d[i],space=True)
else:
    print("No")