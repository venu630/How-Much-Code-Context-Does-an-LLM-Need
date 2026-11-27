# -*- coding: utf-8 -*-
import bisect
import heapq
import math
import random
import sys
from collections import Counter, defaultdict, deque
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
from functools import lru_cache, reduce
from itertools import combinations, combinations_with_replacement, product, permutations
from operator import add, mul, sub

sys.setrecursionlimit(100000)
input = sys.stdin.readline
INF = 2**62-1

def read_int():
    return int(input())


def read_int_n():
    return list(map(int, input().split()))


def read_float():
    return float(input())


def read_float_n():
    return list(map(float, input().split()))


def read_str():
    return input().strip()


def read_str_n():
    return list(map(str, input().split()))


def error_print(*args):
    print(*args, file=sys.stderr)


def mt(f):
    import time

    def wrap(*args, **kwargs):
          
           
          

        error_print(  , 'sec')
        return ret

    return wrap


def f(n):
      
      
    for i in range(n, n-r, -1):
          
    for i in range(1, r+1):
          
    return ret * 2 + n


class Bisect:
    def __init__(self, func):
          

    def bisect_left(self, x, lo, hi):
        while lo < hi:
              
            if self.__func(mid) < x:
                  
            else:
                  
        return lo

    def bisect_right(self, x, lo, hi):
        while lo < hi:
              
            if x < self.__func(mid):
                  
            else:
                  
        return lo

@mt
def slv(N, M, A):
    A.sort(reverse=True)
    # print(A)
      

        
    if f(i) != M:
          
      

      
    for j in range(i):
            
            

        
      
    [MASK]


    return ans


def main():
       
      
    print(slv(N, M,A))

    # N = 10**5
    # M = random.randint(1, N**2)
    # A = [random.randint(1, 10**5) for _ in range(N)]
    # print(slv(N, M, A))


if __name__ == '__main__':
    main()