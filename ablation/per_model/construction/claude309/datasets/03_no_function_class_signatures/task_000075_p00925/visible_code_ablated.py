#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
return list(map(int, sys.stdin.readline().split()))
return int(sys.stdin.readline())
return list(map(list, sys.stdin.readline().split()))
return list(sys.stdin.readline())[:-1]
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
    return l
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
    return l
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
    return l
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
    return l
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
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
    [MASK]
    return

#B
    return

#C
    return

#D
    return

#E
    return

#F
    return

#G
    return

#H
    return

#I
    return

#J
    return

#Solve
if __name__ == "__main__":
    A()