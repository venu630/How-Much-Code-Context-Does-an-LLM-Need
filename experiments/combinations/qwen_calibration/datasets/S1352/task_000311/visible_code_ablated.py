from heapq import heappush, heappop, heapify
from collections import deque, defaultdict, Counter
import itertools
from itertools import permutations, combinations
import sys
import bisect
import string
import math
import time

input = sys.stdin.readline

sys.setrecursionlimit(2147483647)


def I():  input()


def MI():  input()


def LI():     input()


def LI_():     input()


def StoI():     input()


def ItoS(nn):  


def input():  sys.stdin.readline()


def show(*inp, end='\n'):
        print(*inp, end=end)


YN = ['Yes', 'No']
MOD = 10**9+7
inf = float('inf')
l_alp = string.ascii_lowercase
u_alp = string.ascii_uppercase
ts = time.time()
sys.setrecursionlimit(10**6)


def main():
    N=int(input())
    number=str(N)
    L=len(number)
    dp= [[[[[0for t in range(2)]
                for f in range(2)]
                for s in range(2)]
                for smaller in range(2)]
                for j in range(L+1)]

    n= []
    for i in range(L):
        n.append(int(number[i]))

    dp[0][0][0][0][0]=1

    for k in range(L):
        for smaller in range(2):
            for s in range(2):
                for f in range(2):
                    for t in range(2):
                        li= [0,7,5,3]if smaller else [q for q in [0,7,5,3]if q<=n[k]]
                        for m in li:
                                    dp[k+1][smaller or m<n[k]][s==1or m==7][f==1or m==5][t==1or m==3]+=dp[k][smaller][s][f][t]
                                    dp[k+1][smaller or m<n[k]][s==1or m==7][f==1or m==5][t==1or m==3]+=dp[k][smaller][s][f][t]
                                    dp[k+1][smaller or m<n[k]][s==1or m==7][f==1or m==5][t==1or m==3]+=dp[k][smaller][s][f][t]
                                    dp[k+1][smaller or m<n[k]][s==1or m==7][f==1or m==5][t==1or m==3]+=dp[k][smaller][s][f][t]
                            [MASK]

    print(dp[L][0][1][1][1] + dp[L][1][1][1][1])


    main()