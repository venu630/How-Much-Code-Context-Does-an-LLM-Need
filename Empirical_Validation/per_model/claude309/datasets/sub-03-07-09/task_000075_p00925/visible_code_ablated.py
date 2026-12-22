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
    

    

    

    

    

    

    

    

    

    

if __name__ == "__main__":
    A()