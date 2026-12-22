#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import array
from bisect import *
from collections import *
import fractions
import heapq 
from itertools import *
import math
import random
import re
import string
import sys

def S(k):
    return sum(int(x) for x in str(k))
def T(k):
    return k / S(k)

def exp1():
    
    for k in range(1, 1300):
        # print("{}/S({}) = {}".format(k, k, k / S(k)))
        print("{}\t{}".format(k, k / S(k)))
    
    
    MAX = 10300000
    ans = [None] * MAX
    for k in range(1, MAX):
        # print("{}/S({}) = {}".format(k, k, k / S(k)))
        # print("{}\t{}".format(k, k / S(k)))
        ans[k] = k / S(k)
    
    mins = [None] * MAX
    k = MAX - 1
    mins[k] = ans[k]
    k -= 1
    while k >= 1:
        if (ans[k] <= mins[k+1]):
            print("{} is answer".format(k))
        mins[k] = min(mins[k+1], ans[k])
        k -= 1


def exp2():
    start = 10
    end = 99
    idx = -1
    while True:
        mn = 1e20
        for i in range(start, end + 1):
            res = T(i)
            if res < mn:
                mn = res
                idx = i
        print("start, end, mn, idx = {}, {}, {}, {}".format(start, end, mn, idx))
        start *= 10
        end = end * 10 + 9

def exp3():
    MAX = 10000
    ans = [None] * MAX

    for i in range(1000, 9999):
        num_str = str(i) + '999999999'
        num = int(num_str)
        ans[i] = T(i)

    print(ans)
    
    mins = [None] * MAX
    k = 9998
    mins[k] = ans[k]
    k -= 1
    while k >= 1000:
        if (ans[k] <= mins[k+1]):
            print("{} is answer".format(k))
        mins[k] = min(mins[k+1], ans[k])
        k -= 1

        # mytest(num)


# exp1()
# exp2()
# exp3()

ans = list(range(1, 10))
for i in range(19, 100, 10):
    ans.append(i)
for i in range(199, 1000, 100):
    ans.append(i)

nine = '99'
to = 19
while ans[-1] < 10000000000000000:
    for i in range(10, to):
        tmp = int(str(i) + nine)
        ans.append(tmp)
    for j in range(to, 100, 10):
        tmp = int(str(j) + nine)
        ans.append(tmp)

    nine += '9'
    
    to += 10
    if to > 99:
        to = 19

# # 適当
# while ans[-1] < 10000000000000000:
#     ans.append(ans[-1] * 10 + 9)

# for a in ans:
#     print(a)
    
# def mytest(k):
#     print("{}/S({}) = {}".format(k, k, k / S(k)))

# mytest(1000000000000)
# mytest(1099999999999)
# mytest(1009999999999)
# mytest(1019999999999)
# mytest(1029999999999)
# mytest(9999999999999)

    
K = int(input())
ans = ans[:K]
for a in ans:
    print(a)
        
    

