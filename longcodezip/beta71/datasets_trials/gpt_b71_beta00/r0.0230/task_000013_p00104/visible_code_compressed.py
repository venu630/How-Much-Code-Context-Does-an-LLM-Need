# coding=utf-8

###
### for python program
###

import sys
import math

# math class

# ... 












def get_input():
    N = []
    while True:
        try:
            N.append(input())
            #N.append(int(input()))
            #N.append(float(input()))
        except EOFError:
            break
    return N

while True:
    H, W = [int(x) for x in input().split()]
    if H==0 and W==0:
        break
    M = []
    for i in range(H):
        M.append(input())

    root = []
    x = 0
    y = 0
    [MASK]