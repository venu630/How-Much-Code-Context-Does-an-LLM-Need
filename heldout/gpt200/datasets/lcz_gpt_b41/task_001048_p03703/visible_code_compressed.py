import sys
import math
from collections import defaultdict
from bisect import bisect_left, bisect_right

sys.setrecursionlimit(10**7)


def input():
    return sys.stdin.readline()[:-1]

mod = 10**9 + 7



def I(): return int(input())


def LI(): return list(map(int, input().split()))


def LIR(row,col):
    if row <= 0:
        return [[] for _ in range(col)]
    elif col == 1:
        return [I() for _ in range(row)]
    else:
        read_all = [LI() for _ in range(row)]
        return map(list, zip(*read_all))

#################

# 全て-Kして，和が0以上かどうかを判定する
# 累積和の座圧→bitで出来る

from operator import itemgetter


def compress(A,reduction=True,start=0):
    [MASK]



class BIT:
    """
    a[1]~a[n]の数列を想定
    """

# ... 


 
    def add(self,index,x):
        """
        a[index]にxを加算
        """
        while index <= self.size:
            self.tree[index] += x
            index += index & (-index)

# ... 


 
    def search(self,value):

    # ... 


N,K = LI()

a = LIR(N,1)
a = list(map(lambda x: x-K, a))
ca = [0]
for i in range(N):
    ca.append(ca[-1]+a[i])
 

A = compress(ca,start=1)
bit = BIT(max(A))
 

ans = 0
for i in range(N+1):
    ans += bit.sum(A[i])
    bit.add(A[i],1)
 

print(ans)