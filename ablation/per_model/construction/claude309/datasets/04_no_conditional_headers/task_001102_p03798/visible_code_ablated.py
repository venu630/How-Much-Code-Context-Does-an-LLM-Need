#!/usr/bin/env python3

import sys
import math
from bisect import bisect_right as br
from bisect import bisect_left as bl
sys.setrecursionlimit(2147483647)
from heapq import heappush, heappop,heappushpop
from collections import defaultdict
from itertools import accumulate
from collections import Counter
from collections import deque
from operator import itemgetter
from itertools import permutations
mod = 10**9 + 7
inf = float('inf')
def I(): return int(sys.stdin.readline())
def LI(): return list(map(int,sys.stdin.readline().split()))

n = I()
s = input()
t = [1 if i == 'o' else 0 for i in s]
def generate(res):
    for i in range(1,n):
            [MASK]
                    res.append(0)
                    res.append(1)
                    res.append(1)
                    res.append(0)
    return res

def ret(ans):
    res = ''
    for i in ans:
            res += 'S'
            res += 'W'
    return res

ans1 = [1]
ans2 = [1]
ans3 = [1]
ans4 = [1]
    ans1.append(1)
    ans2.append(0)
    res1 = generate(ans1)
    res2 = generate(ans2)
        print(ret(res1[:-1]))
        quit()
        print(ret(res2[:-1]))
        quit()
    ans3.append(1)
    ans4.append(0)
    res3 = generate(ans3)
    res4 = generate(ans4)
        print(ret(res3[:-1]))
        quit()
        print(ret(res4[:-1])) 
        quit()


ans5 = [0]
ans6 = [0]
ans7 = [0]
ans8 = [0]
    ans5.append(1)
    ans6.append(0)
    res5 = generate(ans5)
    res6 = generate(ans6)
        print(ret(res5[:-1]))
        quit()
        print(ret(res6[:-1]))
        quit()

    ans7.append(1)
    ans8.append(0)
    res7 = generate(ans7)
    res8 = generate(ans8)
        print(ret(res7[:-1]))
        quit()
        print(ret(res8[:-1]))
        quit()

print(-1)