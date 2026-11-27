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
                 
         


class PriorityQueue:
    def __init__(self, l=[]):
        self.__q = l
        heapq.heapify(self.__q)
        

    def push(self, n):
        heapq.heappush(self.__q, n)
        

    def pop(self):
         


MOD = int(1e09) + 7
INF = int(1e15)


def calc(N):
         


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
    m3 = mode1.index(sorted(mode1)[-2]) if len(mode1) != 1 else -1
    m4 = mode2.index(sorted(mode2)[-2]) if len(mode2) != 1 else -1
    c1, c2, c3, c4 = 0, 0, 0, 0
    for i in range(N):
        if i % 2 == 0:
            if V[i] != m1:
                c1 += 1
            if V[i] != m3:
                c3 += 1
        else:
            if V[i] != m2:
                c2 += 1
            if V[i] != m4:
                c4 += 1
    print(min(c1+c4, c2+c3))
    


if __name__ == "__main__":
    main()