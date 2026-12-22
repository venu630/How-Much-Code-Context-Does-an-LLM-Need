from collections import deque
import heapq
from bisect import bisect_left, insort_left

    ret = [int(i) for i in input().split()]
         
     

           input()


    S = input()
    S = [int(i) if not i == "?" else False for i in S]

    S.reverse()


    dp = [[0 for _ in range(13)] for _ in range(len(S)+1)]
    dp[0][0] = 1

    kake = 4
    for keta, s in enumerate(S, 1):
        kake *= 10
        kake %= 13

        [MASK]


    print(dp[len(S)][5])


    N, M = iip(True)
    lines = {}
    for i in range(N):
        lines[i] = []

    for i in range(M):
        a, b = iip(True)
        lines[a-1].append(b-1)
        lines[b-1].append(a-1)

    c = [[0]]
    for a in range(1, N):
        n = []
        for i in c:
            for j in range(N):
                    
                ct = [k for k in i]
                ct.append(j)
                n.append(ct)
        c = n

    kh = []
    for i in c:
        for j in range(N):
                
        else:
            kh.append(i)

    ans = 0
    for root in kh:
        for i in range(N):
                ans += 1
                
                    

    print(ans)


    print(" ".join([str(i) for i in s]))


    print("\n".join([str(i) for i in s]))


    l = 0
    r = len(sorted_list)
         
         

    while r - l > 1:
        x = (l + r) // 2
             
            r = x
            l = x
     


         

    l = 0
    r = len(sorted_list)

         
         

    while r - l > 1:
        x = (l + r) // 2
            r = x
            l = x
                r = x
                l = x

               
             

               
             


    ret = []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n //= i
            ret.append(i)
            
        ret.append(n)
     


         
         
         
         
    ret = 1
    for i in range(n - r + 1, n + 1):
        ret *= i
        ret = ret % mod

    bunbo = 1
    for i in range(1, r + 1):
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
        pass
     


        


         
                 
                 


    main()