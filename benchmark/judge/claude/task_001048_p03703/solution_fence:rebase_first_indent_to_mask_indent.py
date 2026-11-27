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
    Looking at the code, I need to implement the `compress` function that takes an array `A`, and returns a compressed (coordinate-compressed) version of it.

    The function needs to:
    1. Map values to ranks (1-indexed based on `start=1` in the call)
    2. Return the compressed array where each value is replaced by its rank

    Looking at how it's used:
    - `A = compress(ca, start=1)` - compresses the prefix sum array
    - `bit = BIT(max(A))` - creates BIT of size equal to max compressed value
    - `bit.sum(A[i])` - queries sum up to rank A[i]
    - `bit.add(A[i], 1)` - adds at rank A[i]

    The logic counts pairs where `ca[j] >= ca[i]` for `j > i` (since we add `ca[i]` to BIT before processing `ca[i+1]`, etc.), which corresponds to subsequences with mean >= K.

    The compress function should return a list of 1-indexed ranks:

        sorted_unique = sorted(set(A))
        rank = {v: i+start for i, v in enumerate(sorted_unique)}
        return [rank[v] for v in A]

class BIT:
    """
    a[1]~a[n]の数列を想定
    """

    def __init__(self,n):
        self.size = n
        self.tree = [0]*(n+1)
 
    def add(self,index,x):
        """
        a[index]にxを加算
        """
        while index <= self.size:
            self.tree[index] += x
            index += index & (-index)
 
    def sum(self,index):
        """
        a[1]~a[index]の和
        """
        s = 0
        while index:
            s += self.tree[index]
            index -= index & (-index)
        return s
 
    def search(self,value):
        """
        sum(index) >= value を満たす最小のindex
        sum(n) < value のとき n+1 を返す
        """
        i = 0
        s = 0
        step = 1 << (self.size.bit_length() - 1)
        while step:
            if i+step <= self.size and s + self.tree[i+step] < value:
                i += step
                s += self.tree[i]
            step >>= 1
        return i + 1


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
