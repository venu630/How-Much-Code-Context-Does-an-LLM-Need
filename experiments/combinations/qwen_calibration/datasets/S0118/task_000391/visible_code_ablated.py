from heapq import heappush, heappop, heapify
from collections import deque, defaultdict, Counter
import itertools
from itertools import permutations, combinations, accumulate
import sys
import bisect
import string
import math
import time


 


  


 


  


     


     


     


 


 


    if show_flg:
        


        


# sys.setrecursionlimit(10**6)


# show_flg = True


    N, P = MI()
    A = LI()
    total = sum(A)
    dp = [0] * (total+1)
    dp[0] = 1

    # tmp = [0] * (total+1)
    # for i in range(2 ** N):
    #     groups = []
    #     for j in range(N):
    #         if ((i >> j) & 1):
    #             groups.append(A[j])
    #     tmp[sum(groups)] += 1

    # print(tmp)

    [MASK]

    ans = 0
        if i % 2 == P:
            ans += dp[i]
    


if __name__ == '__main__':
    main()