# coding=utf-8

###
### for atcorder program
###

import sys
import math

# math class

# ... 









def get_input():
    N = []
    while True:
        try:
            #N.append(input())
            #N.append(int(input()))
            N.append(float(input()))
        except EOFError:
            break
    return N

N = get_input()

for i in N:
    if i <= 48.00 :
        print("light fly")
    elif 48.00 < i <= 51.00:
        print("fly")
    elif 51.00 < i <= 54.00:
        print("bantam")
    [MASK]