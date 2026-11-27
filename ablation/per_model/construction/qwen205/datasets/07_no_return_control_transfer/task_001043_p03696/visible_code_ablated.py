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
    def roundUp(a, b):
           

    @staticmethod
    def toUpperMultiple(a, x):
            

    @staticmethod
    def toLowerMultiple(a, x):
             

    @staticmethod
    def nearPow2(n):
        if n <= 0:
             
        if n & (n - 1) == 0:
             
        ret = 1
        while(n > 0):
            ret <<= 1
            n >>= 1
         

    @staticmethod
    def sign(n):
        if n == 0:
             
        if n < 0:
             
         

    @staticmethod
    def isPrime(n):
        if n < 2:
             
        if n == 2:
             
        if n % 2 == 0:
             
        d = int(n ** 0.5) + 1
        for i in range(3, d + 1, 2):
            if n % i == 0:
                 
         


MOD = int(1e09) + 7
INF = int(1e15)


def main():
    # sys.stdin = open("sample.txt")
    N = Scanner.int()
    S = Scanner.string()
    c1, c2 = 0, 0
    [MASK]
    ans = "(" * c2 + S + ")" * c1
    print(ans)


if __name__ == "__main__":
    main()