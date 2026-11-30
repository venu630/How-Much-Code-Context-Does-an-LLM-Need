import sys
import math
from collections import defaultdict
from bisect import bisect_left, bisect_right

sys.setrecursionlimit(10**7)


def input():
    return sys.stdin.readline()[:-1]

mod = 10**9 + 7

# ... 


def LI(): return list(map(int, input().split()))

# ... 



class BIT:
    """
    a[1]~a[n]の数列を想定
    """

# ... 




 
    def search(self,value):

    # ... 

A = LI()
 

    # ... 

ans = float('inf')
 

# 2本目の区切りを i/i+1 の境目とする
# 左右2つの区間は，それぞれ差が最小になるように区切ると最適
for i in range(1,N-2):
    l_sum = bit.sum(i+1)
    r_sum = sumA-l_sum
    p = bit.search(l_sum+r_sum/2)
    if p == i+2:
        r_max = bit.sum(p)-bit.sum(i+1)
        r_min = r_sum-r_max
    elif p == N:
        r_min = bit.sum(p-1)-bit.sum(i+1)
        r_max = r_sum-r_min
    else:
        max1 = bit.sum(p)-bit.sum(i+1)
        min1 = r_sum-max1
        max2 = min1+A[p-1]
        min2 = max1-A[p-1]
        if max1-min1 < max2-min2:
            r_max = max1
            r_min = min1
        else:
            r_max = max2
            r_min = min2
 

    p = bit.search(l_sum/2)
    [MASK]

    # ... 

print(ans)