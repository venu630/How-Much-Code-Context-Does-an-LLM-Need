import sys
from collections import defaultdict, deque, Counter
import math

from bisect import bisect_left, bisect_right

sys.setrecursionlimit(1000000)

input = sys.stdin.readline

getS = lambda: input().strip()
getN = lambda: int(input())
getList = lambda: list(map(int, input().split()))
getZList = lambda: [int(x) - 1 for x in input().split()]

INF = 10 ** 20
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)


    return (npk(n, k, kaijyo) * divide(kaijyo[k])) % MOD


    if k == 0 or k == n:
        return n % MOD
    return (kaijyo[n] * divide(kaijyo[n-k])) % MOD


      
    for i in range(1, n + 1):
        ret.append(   )
    return ret


          
        while (n >= 1):
                
                

                

        return lch + rch
        return 0

            
          
        while (k):
                  
                       

            
            
          
        [MASK]
        return s

          
        while (idx <= self.size):
            print(self.arr[idx - 1:idx * 2 - 1])
              


       
      
      
          
          
      
    for i in range(q):
           
        qs_append((ql, qr, i))

    qs.sort(key=lambda x: x[1])

      
      
    for qq in qs:
            
        if r > tmpr:
            for i in range(tmpr+1, r+1):

                  
                st.update(i, 1)
                if las[cur] != -1:
                    st.update(las[cur], 0)
                  
              

              





    for an in ans:
        print(an)
      
    for _ in range(n):
        solve()


if __name__ == "__main__":
    solve()