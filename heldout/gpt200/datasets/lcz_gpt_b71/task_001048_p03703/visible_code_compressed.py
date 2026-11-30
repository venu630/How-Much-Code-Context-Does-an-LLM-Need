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


def compress(A,reduction=True,start=0):
    [MASK]



class BIT:
    """
    a[1]~a[n]の数列を想定
    """

# ... 




 
    def search(self,value):

    # ... 


N,K = LI()

    # ... 

A = compress(ca,start=1)
bit = BIT(max(A))
 

ans = 0
for i in range(N+1):
    ans += bit.sum(A[i])
    bit.add(A[i],1)
 

print(ans)