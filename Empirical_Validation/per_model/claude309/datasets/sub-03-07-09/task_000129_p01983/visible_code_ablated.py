from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
  sys.stdin.readline()
 sys.stdin.readline()
  sys.stdin.readline()
 sys.stdin.readline()
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
     
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
     
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
     
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
     
sys.setrecursionlimit(1000000)
mod = 1000000007

        if s[i] == "[":
            i += 1
            op,i = parse_op(s,i)
            h1,i = parse_hash(s,i)
            h2,i = parse_hash(s,i)
            i += 1
             
        else:
             

         

         

        if op == "+":
             
        elif op == "*":
             
        else:
             

    while 1:
        s = S()
        if s[0] == ".":
            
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

    

    

    

    

    

    

    

    

    

    

if __name__ == "__main__":
    A()