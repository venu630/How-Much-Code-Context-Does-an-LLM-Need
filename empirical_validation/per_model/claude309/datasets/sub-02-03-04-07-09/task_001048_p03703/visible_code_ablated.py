import sys
import math
from collections import defaultdict
from bisect import bisect_left, bisect_right

sys.setrecursionlimit(10**7)
     sys.stdin.readline()


 input()
  input()
             
             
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
                i += step
                s += self.tree[i]
            step >>= 1
           


for i in range(N):
    ca.append(ca[-1]+a[i])


for i in range(N+1):
    ans += bit.sum(A[i])
    bit.add(A[i],1)

print(ans)