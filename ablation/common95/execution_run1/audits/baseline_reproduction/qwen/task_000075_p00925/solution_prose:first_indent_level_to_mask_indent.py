#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS():return list(map(list, sys.stdin.readline().split()))
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
    return l
def LIR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
    return l
def SR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
    return l
def LSR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
    return l
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    s = input()
    c = I()
    a = eval(s)
    b = int(s[0])
    n = len(s)
    if n == 1:
        if int(s[0]) == c:
            print("U")
        else:
            print("I")
        quit()
    key = 0 if s[1] == "+" else 1
    for i in range(2,n):
        if not i%2:
            if key:
                b *= int(s[i])
            else:
                b += int(s[i])
        else:
            key = 0 if s[i] == "+" else 1
    # Calculate multiplication-first result
    tokens = []
    i = 0
    while i < n:
        if i % 2 == 0:
            tokens.append(int(s[i]))
        else:
            tokens.append(s[i])
        i += 1
    
    # Process multiplications first
    i = 0
    while i < len(tokens):
        if tokens[i] == '*':
            left = tokens[i-1]
            right = tokens[i+1]
            tokens = tokens[:i-1] + [left * right] + tokens[i+2:]
            i -= 1
        elif tokens[i] == '+':
            i += 1
        else:
            i += 1
    
    # Now process additions
    result_m = tokens[0]
    i = 1
    while i < len(tokens):
        if tokens[i] == '+':
            result_m += tokens[i+1]
        i += 2
    
    # Check which rules match Bob's answer
    m_match = (result_m == c)
    l_match = (b == c)
    
    if m_match and l_match:
        print("U")
    elif m_match:
        print("M")
    elif l_match:
        print("L")
    else:
        print("I")
    return

#B
def B():
    return

#C
def C():
    return

#D
def D():
    return

#E
def E():
    return

#F
def F():
    return

#G
def G():
    return

#H
def H():
    return

#I
def I_():
    return

#J
def J():
    return

#Solve
if __name__ == "__main__":
    A()

