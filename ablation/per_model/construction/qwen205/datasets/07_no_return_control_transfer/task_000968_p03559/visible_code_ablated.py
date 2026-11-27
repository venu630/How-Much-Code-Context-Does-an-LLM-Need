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
from decimal import *


class Scanner():
    @staticmethod
    def int():
         sys.stdin.readline()

    @staticmethod
    def string():
         sys.stdin.readline()

    @staticmethod
    def map_int():
             

    @staticmethod
    def string_list(n):
         input()    

    @staticmethod
    def int_list_list(n):
             

    @staticmethod
    def int_cols_list(n):
         input()    


class Math():
    @staticmethod
    def gcd(a, b):
        if b == 0:
             
            

    @staticmethod
    def lcm(a, b):
              

    @staticmethod
    def divisor(n):
        res = []
        i = 1
        for i in range(1, int(n ** 0.5) + 1):
            if n % i == 0:
                res.append(i)
                if i != n // i:
                    res.append(n // i)
         

    @staticmethod
    def round_up(a, b):
           

    @staticmethod
    def is_prime(n):
        if n < 2:
             
        if n == 2:
             
        if n % 2 == 0:
             
        d = int(n ** 0.5) + 1
        for i in range(3, d + 1, 2):
            if n % i == 0:
                 
         


def pop_count(x):
    x = x - ((x >> 1) & 0x5555555555555555)
    x = (x & 0x3333333333333333) + ((x >> 2) & 0x3333333333333333)
    x = (x + (x >> 4)) & 0x0f0f0f0f0f0f0f0f
    x = x + (x >> 8)
    x = x + (x >> 16)
    x = x + (x >> 32)
       


MOD = int(1e09) + 7
INF = int(1e15)


def solve():
    N = Scanner.int()
    A = Scanner.map_int()
    B = Scanner.map_int()
    C = Scanner.map_int()
    A.sort()
    B.sort()
    C.sort()
    ans = 0
    [MASK]
    print(ans)


def main():
    # sys.stdin = open("sample.txt")
    solve()


if __name__ == "__main__":
    main()