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


    def map_int():
        return [int(x) for x in Scanner.string().split()]

    @staticmethod


    def string_list(n):
        return [input() for i in range(n)]

    @staticmethod


    def int_list_list(n):
        return [Scanner.map_int() for i in range(n)]

    @staticmethod


    def int_cols_list(n):
        return [int(input()) for i in range(n)]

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




def main():
    # sys.stdin = open("sample.txt")
    S = Scanner.string()
    ans = INF
    [MASK]
    print(ans)
    return


if __name__ == "__main__":
    main()