from heapq import heappush, heappop, heapify
from collections import deque, defaultdict, Counter
import itertools
from itertools import permutations, combinations, accumulate
import sys
import bisect
import string
import math
import time


def I(): return int()


def MI(): return map(int, .split())


def S(): return 


def MS(): return map(str, .split())


def LI(): return [int(i) for i in .split()]


def LI_(): return [int(i)-1 for i in .split()]


def StoI(): return [ord(i)-97 for i in ]


def ItoS(nn): return chr(nn+97)


def input(): return .rstrip()


def show(*inp, end='\n'):
    if show_flg:
        


def print_matrix(mat):
    for i in range(len(mat)):
        


YNL = {False: 'No', True: 'Yes'}
YNU = {False: 'NO', True: 'YES'}
MOD = 10**9+7
inf = float('inf')
IINF = 10**10
l_alp = string.ascii_lowercase
u_alp = string.ascii_uppercase
ts = time.time()
# sys.setrecursionlimit(10**6)
nums = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']


# show_flg = True
show_flg = False


def main():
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
    for i in range(total+1):
        if i % 2 == P:
            ans += dp[i]
    


if __name__ == '__main__':
    main()