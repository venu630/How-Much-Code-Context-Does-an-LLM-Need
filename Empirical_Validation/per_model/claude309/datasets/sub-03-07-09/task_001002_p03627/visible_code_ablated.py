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

    

    

    

    n = I()
    a = LI()
    f = defaultdict(int)
    for i in a:
        f[i-1] += 1
        f[i] += 1
        f[i+1] += 1
    print(max(f.values()))
    

    n = I()
    a = LI()
    f = defaultdict(int)
    f[0] = 4
    for i in a:
        f[i] += 1
    f = list(map(list, f.items()))
    f.sort(key = lambda x:-x[0])
    ans = 1
    k = 0
    [MASK]
    

    

    

    

    

    

if __name__ == "__main__":
    E()