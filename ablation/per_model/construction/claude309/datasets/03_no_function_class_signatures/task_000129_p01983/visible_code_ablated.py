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
        if s[i] == "[":
            i += 1
            op,i = parse_op(s,i)
            h1,i = parse_hash(s,i)
            h2,i = parse_hash(s,i)
            i += 1
            return calc(op,h1,h2),i
        else:
            return parse_letter(s,i)

        return s[i],i+1

        return s[i],i+1

        if op == "+":
            return h1|h2
        elif op == "*":
            return h1&h2
        else:
            return h1^h2

    while 1:
        s = S()
        if s[0] == ".":
            break
        t = S()
        n = len(s)
        s0 = [s[i] for i in range(n)]
        for i in range(n):
            if s0[i] == "a":
                s0[i] = int(t[0])
            elif s0[i] == "b":
                s0[i] = int(t[1])
            elif s0[i] == "c":
                s0[i] = int(t[2])
            elif s0[i] == "d":
                s0[i] = int(t[3])
        p = parse_hash(s0,0)[0]
        ans = 0
        for a in range(10):
            [MASK]
        print(p,ans)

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