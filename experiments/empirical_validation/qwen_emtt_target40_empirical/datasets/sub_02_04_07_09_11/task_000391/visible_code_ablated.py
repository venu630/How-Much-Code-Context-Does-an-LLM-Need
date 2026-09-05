from heapq import heappush, heappop, heapify
from collections import deque, defaultdict, Counter
import itertools
from itertools import permutations, combinations, accumulate
import sys
import bisect
import string
import math
import time


def I():  input()


def MI():  input()


def S():  input()


def MS():  input()


def LI():     input()


def LI_():     input()


def StoI():     input()


def ItoS(nn):  


def input():  sys.stdin.readline()


def show(*inp, end='\n'):
        print(*inp, end=end)


def print_matrix(mat):
    for i in range(len(mat)):
        print(*mat[i])






def main():
    N,P=MI()
    A=LI()
    total=sum(A)
    dp= [0]* (total+1)
    dp[0]=1



    [MASK]

    ans=0
    for i in range(total+1):
            ans+=dp[i]
    print(ans)


    main()