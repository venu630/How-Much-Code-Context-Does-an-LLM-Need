# coding=utf-8

###
### for python program
###

import sys
import math

# math class

# ... 













def printA(A):
    N = len(A)
    for i, n in enumerate(A):
        print(n, end='')
        if i != N-1:
            print(' ', end='')
    print()

# リスト内包表記 ifあり
# [x-k if x != 0 else x for x in C]

# ソート（代入する必要なし）
# N.sort()

# 10000個の素数リスト
# P = mymath.pnum_eratosthenes(105000)


 
def get_input():
    N = []
    while True:
        try:
            N.append(input())
            #N.append(int(input()))
            #N.append(float(input()))
            #N.append([int(x) for x in input().split()])
        except EOFError:
            break
    return N
 

                # ... 

for S in D:
    ans = 0
    temp = ''
    for s in S:
        if s == 'I':
            ans += 1
        elif s == 'V':
            if temp == 'I':
                ans += 3
            else:
                ans += 5
        elif s == 'X':
            if temp == 'I':
                ans += 8
            else:

                ans += 10
        [MASK]

                # ... 