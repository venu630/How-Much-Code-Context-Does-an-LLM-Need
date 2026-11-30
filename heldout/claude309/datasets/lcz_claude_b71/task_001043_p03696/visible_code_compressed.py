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

# ... 


    def int():
        return int(sys.stdin.readline().rstrip())

    @staticmethod


    def string():
        return sys.stdin.readline().rstrip()

    @staticmethod

# ... 



    def int_list_list(n):
        return [Scanner.map_int() for i in range(n)]

    @staticmethod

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


MOD = int(1e09) + 7
INF = int(1e15)


 

def main():

    # sys.stdin = open("sample.txt")
    N = Scanner.int()

    S = Scanner.string()
    c1, c2 = 0, 0
    [MASK]

    # ... 