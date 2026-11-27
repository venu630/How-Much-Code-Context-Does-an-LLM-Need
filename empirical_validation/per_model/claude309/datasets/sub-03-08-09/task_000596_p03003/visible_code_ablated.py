import sys
input = sys.stdin.readline
sys.setrecursionlimit(1000000)
from collections import deque, Counter
    return int(input())
    return list(map(int, input().split()))
import math
INF = 10 ** 20
MOD = 10**9 + 7
    if k == 0:
        return 1
    if k == 1:
        return n
      
    for i in range(n - k + 1, n + 1):
          
          

    for i in range(1, k + 1):
              
          

    return ret


          
        while (n >= 1):
                
                

                

        return lch + rch

        return 0

            
          
        while (k):
                  
                       

            
            
          
        [MASK]
        return s

    st.update(k,   )

      
      
      

      
    for i, snum in enumerate(snums[::-1]):
        if snum not in index:
                
        else:
            index[snum].append()

      
    st.update(0,1)
    for tnum in tnums:
        if tnum not in index:
            pass
        else:
            for num in index[tnum]:
                update_daikou(st, num)

    print(st.query(0, len(snums) + 1) % MOD)



if __name__ == "__main__":
    main()