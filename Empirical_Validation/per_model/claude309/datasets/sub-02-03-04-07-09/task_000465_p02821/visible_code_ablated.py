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

sys.setrecursionlimit(100000)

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
         

     


    r = 2
    ret = 1
    for i in range(n, n-r, -1):
        ret *= i
    for i in range(1, r+1):
        ret //= i
         


        self.__func = func

        while lo < hi:
            mid = (lo+hi)//2
                lo = mid+1
                hi = mid
         

        while lo < hi:
            mid = (lo+hi)//2
                hi = mid
                lo = mid+1
         

@mt
    A.sort(reverse=True)
    b = Bisect(f)

    i = b.bisect_left(M, 1, N)
        i -= 1
    l = f(i)

    ans = 0
    for j in range(i):
        ans += A[j] * 2
        ans += A[j] * (i-1)

    rem = M - l
    j = 0
    [MASK]


     


    N, M = read_int_n()
    A = read_int_n()
    print(slv(N, M,A))



    main()