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


     input()


      input()


     input()


      input()


     input()


      input()


    print(*args, file=sys.stderr)


    import time

        s = time.time()
        ret = f(*args, **kwargs)
        e = time.time()

        error_print(e - s, 'sec')
         

     


@mt
               
    
    dp = init()
    dp[0] = [0, []]
    for i in range(N):
        tmp = deepcopy(dp)
        if S[i] == '1':
            
        for j in range(1, M+1):
            k = i + j
            if k > N:
                
            if S[k] == '1':
                
            [MASK]
        dp = tmp

    if dp[N][0] == INF:
         
       


    N, M = read_int_n()
    S = read_str()
    print(slv(N, M, S))


if __name__ == '__main__':
    main()