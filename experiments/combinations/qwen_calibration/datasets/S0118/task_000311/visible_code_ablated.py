from heapq import heappush, heappop, heapify
from collections import deque, defaultdict, Counter
import itertools
from itertools import permutations, combinations
import sys
import bisect
import string
import math
import time


# input = sys.stdin.readline
sys.setrecursionlimit(2147483647)


 


  


     


     


     


 


 


    if show_flg:
        


sys.setrecursionlimit(10**6)


    N = int()
    number = str(N)
    L = len(number)
    dp = [[[[[0 for t in range(2)]
                for f in range(2)]
                for s in range(2)]
                for smaller in range(2)]
                for j in range(L + 1)]

    n = []
        n.append(int(number[i]))

    # k,smaller,7,5,3
    dp[0][0][0][0][0] = 1

                        li = [0, 7, 5, 3] if smaller else [q for q in [0, 7, 5, 3] if q <= n[k]]
                            if k + 2 == L:
                                if s == 1 and f == 0 and t == 0 and m != 7:
                                    dp[k+1][smaller or m < n[k]][s == 1 or m == 7][f == 1 or m == 5][t == 1 or m == 3] += dp[k][smaller][s][f][t]
                                elif s == 0 and f == 1 and t == 0 and m != 5:
                                    dp[k+1][smaller or m < n[k]][s == 1 or m == 7][f == 1 or m == 5][t == 1 or m == 3] += dp[k][smaller][s][f][t]
                                elif s == 0 and f == 0 and t == 1 and m != 3:
                                    dp[k+1][smaller or m < n[k]][s == 1 or m == 7][f == 1 or m == 5][t == 1 or m == 3] += dp[k][smaller][s][f][t]
                                elif m != 0:
                                    dp[k+1][smaller or m < n[k]][s == 1 or m == 7][f == 1 or m == 5][t == 1 or m == 3] += dp[k][smaller][s][f][t]
                                # print('k+2', k)
                            [MASK]
        # print(k+1)
        # print('dp[k+1][0][0][0][0]', dp[k+1][0][0][0][0])
        # print('dp[k+1][0][0][0][1]', dp[k+1][0][0][0][1])
        # print('dp[k+1][0][0][1][0]', dp[k+1][0][0][1][0])
        # print('dp[k+1][0][0][1]11]', dp[k+1][0][0][1][1])
        # print('dp[k+1][0][1][0][0]', dp[k+1][0][1][0][0])
        # print('dp[k+1][0][1][0][1]', dp[k+1][0][1][0][1])
        # print('dp[k+1][0][1][1][0]', dp[k+1][0][1][1][0])
        # print('dp[k+1][0][1][1][1]', dp[k+1][0][1][1][1])
        # print('dp[k+1][1][0][0][0]', dp[k+1][1][0][0][0])
        # print('dp[k+1][1][0][0][1]', dp[k+1][1][0][0][1])
        # print('dp[k+1][1][0][1][0]', dp[k+1][1][0][1][0])
        # print('dp[k+1][1][0][1][1]', dp[k+1][1][0][1][1])
        # print('dp[k+1][1][1][0][0]', dp[k+1][1][1][0][0])
        # print('dp[k+1][1][1][0][1]', dp[k+1][1][1][0][1])
        # print('dp[k+1][1][1][1][0]', dp[k+1][1][1][1][0])
        # print('dp[k+1][1][1][1][1]', dp[k+1][1][1][1][1])
        # print('=========================')

    # print(dp[L][0][1][1][1])
    # print(dp[L][1][1][1][1])
    


if __name__ == '__main__':
    main()