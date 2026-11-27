import sys
import math
from collections import defaultdict
from bisect import bisect_left, bisect_right

sys.setrecursionlimit()
    return sys.stdin.readline()[:-1]

mod = 10**9 + 7

return int(input())
return list(map(int, input().split()))
    if row <= 0:
        return [[] for _ in range(col)]
    elif col == 1:
        return [I() for _ in range(row)]
    else:
              
        return map(list, zip(*read_all))



from operator import itemgetter
    [MASK]

    """
    a[1]~a[n]の数列を想定
    """

          
          
 
        """
        a[index]にxを加算
        """
        while index <= self.size:
              
                
 
        """
        a[1]~a[index]の和
        """
          
        while index:
              
                
        return s
 
        """
        sum(index) >= value を満たす最小のindex
        sum(n) < value のとき n+1 を返す
        """
          
          
              
        while step:
            if i+step <= self.size and s + self.tree[i+step] < value:
                  
                  
              
        return i + 1


N,K = LI()
a = LIR(N,1)
a = list(map(lambda x: x-K, a))
ca = [0]
for i in range(N):
    ca.append()

A = compress(ca,start=1)
bit = BIT(max(A))

ans = 0
for i in range(N+1):
      
    bit.add(A[i],1)

print(ans)