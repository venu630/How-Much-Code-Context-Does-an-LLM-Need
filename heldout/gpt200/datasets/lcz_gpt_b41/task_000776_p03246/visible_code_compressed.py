# -*- coding: utf-8 -*-
import sys
import math
import os
import itertools
import string
import heapq
import _collections
from collections import Counter
from collections import defaultdict
from functools import lru_cache
import bisect
import re
import queue

# ... 


    def int():
        return int(sys.stdin.readline().rstrip())

    @staticmethod


    def string():
        return sys.stdin.readline().rstrip()

    @staticmethod

# ... 


    def string_list(n):
        return [input() for i in range(n)]

    @staticmethod


    def int_list_list(n):
        return [Scanner.map_int() for i in range(n)]

    @staticmethod


    def int_cols_list(n):
        return [int(input()) for i in range(n)]

# ... 









    def isPrime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        d = int(n ** 0.5) + 1
        for i in range(3, d + 1, 2):
            if n % i == 0:
                return False
        return True

# ... 


    def __init__(self, l=[]):
        self.__q = l
        heapq.heapify(self.__q)
        return



    def push(self, n):
        heapq.heappush(self.__q, n)
        return



    def pop(self):
        return heapq.heappop(self.__q)


MOD = int(1e09) + 7
INF = int(1e15)




def calc(N):
    return sum(int(x) for x in str(N))


 

def main():

    # sys.stdin = open("sample.txt")
    N = Scanner.int()

    V = Scanner.map_int()
    V_MAX = int(1e05) + 1
    mode1, mode2 = [0] * V_MAX, [0] * V_MAX
    for i in range(N):
        if i % 2 == 0:
            mode1[V[i]] += 1
        else:
            mode2[V[i]] += 1
 

    m1, m2 = mode1.index(max(mode1)), mode2.index(max(mode2))
    [MASK]

    # ... 

            if V[i] != m2:
                c2 += 1
            if V[i] != m4:
                c4 += 1
    print(min(c1+c4, c2+c3))
    return
 


if __name__ == "__main__":
    main()