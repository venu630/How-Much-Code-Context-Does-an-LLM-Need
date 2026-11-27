import sys
import math
from collections import defaultdict
from bisect import bisect_left, bisect_right

sys.setrecursionlimit(10**7)
     sys.stdin.readline()

mod = 10**9 + 7

 input()
  input()
    if row <= 0:
             
    elif col == 1:
             
    else:
        read_all = [LI() for _ in range(row)]
          



from operator import itemgetter
    [MASK]

    """
    a[1]~a[n]の数列を想定
    """

        self.size = n
        self.tree = [0]*(n+1)
 
        """
        a[index]にxを加算
        """
        while index <= self.size:
            self.tree[index] += x
            index += index & (-index)
 
        """
        a[1]~a[index]の和
        """
        s = 0
        while index:
            s += self.tree[index]
            index -= index & (-index)
         
 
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