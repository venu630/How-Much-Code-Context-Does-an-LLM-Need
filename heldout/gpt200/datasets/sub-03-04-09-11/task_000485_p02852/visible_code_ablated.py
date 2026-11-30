import bisect
import heapq
import math
import random
import sys
from collections import Counter, defaultdict, deque
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
from functools import lru_cache, reduce
from itertools import combinations, combinations_with_replacement, product, permutations
from operator import add, mul, sub
from copy import deepcopy
sys.setrecursionlimit(100000)
input = sys.stdin.readline
INF = 2**62-1


    return int(input())


    return list(map(int,input().split()))


    return float(input())


    return list(map(float,input().split()))


    return input().strip()


    return list(map(str,input().split()))


    print(*args, file=sys.stderr)


    import time

        s=time.time()
        ret=f(*args,**kwargs)
        e=time.time()

        error_print(e-s,'sec')
        return ret

    return wrap


@mt
        return [[INF, []]for _ in range(N+1)]
    
    dp=init()
    dp[0]= [0, []]
    for i in range(N):
        tmp=deepcopy(dp)
            continue
        for j in range(1, M+1):
            k=i+j
                break
                continue
            [MASK]
        dp=tmp

        return-1
    return' '.join(map(str,dp[N][1]))


    N,M=read_int_n()
    S=read_str()
    print(slv(N, M, S))


    main()