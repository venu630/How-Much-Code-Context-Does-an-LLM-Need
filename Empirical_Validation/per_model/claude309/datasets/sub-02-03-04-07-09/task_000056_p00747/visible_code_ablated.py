from collections import deque
import heapq
import time
from bisect import bisect_left, insort_left, bisect_right
import sys
import random
import itertools


    ans = solve()

        YesNo(ans)
        

        split_print_space(ans)
        print(ans)



    while True:
        w, h = iip()
            

        edge = {}
        for x in range(w):
            for y in range(h):
                edge[x, y] = []

        for i in range(h*2-1):
            [MASK]


        old_route = {(0, 0):True}
        que = deque()
        que.append((0, 0, 1))

        fin = False
        while True:
                print(0)
                

            x, y, depth = que.popleft()

            for x_target, y_target in edge[x, y]:
                    print(depth+1)
                    fin = True
                    

                    
                old_route[x_target, y_target] = True
                que.append((x_target, y_target, depth+1))

                

















     



    d = input().rstrip("\n").split()
    try:
        ret = [int(i) for i in d]
    except:
        ret = [int(i) if i in _NUMINT_ALL else i for i in d]
             

         
     


        l = l[0] 
    ret = []
    for i in range(l):
        ret.append(iip(listed=listed))
     



    l = len(A)
    while True:
        m = min(A)
        mx = max(A)
             

        for i in range(l):
                A[i] = m
                A[i] %= m


    idx = bisect_left(sorted_list, target)
         
         


    a = random.randint(0, 9)
        sys.exit()

    time.sleep(_START_TIME + t - time.time())
    sys.exit()



    ret = []
    for i in range(N-1):
        a, b, c = iip()
        a -= 1
        b -= 1
        ret[a].append((b, c))
        ret[b].append((a, c))
     



        l.sort(key=lambda x: x[index])
         
        l = list(l)
            



    d = {}
    for i in l:
            d[i] += 1
            d[i] = 1
     



    
                  
             
                
             
         



     



        startcode = ord(startcode)
           input()



        print("Yes")
        print("No")



    for i in s:
        print(i)



    ret = []
    for i in range(2 ** N):
        a = []
        for j in range(N):
            a.append(i % 2)
            i //= 2
        ret.append(a)
     


    print(" ".join([str(i) for i in s]))



    print("\n".join([str(i) for i in s]))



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
     



        



         
                 
                 



    l = left
    r = right
        x = (l + r) // 2
        x = (l + r) / 2
    while r-l > seido:
            x = (l + r) // 2
            x = (l + r) / 2
                r=x
                l=x


            r = x
            l = x

         
         
         
         



        list_ = list(list_)

    l = 0
    r = len(list_)
    x = (l + r) // 2
    while r-l > 1:
        x = (l+r)//2
             
            r = x
            l = x

         
         


        self.parent = list(range(maxnum))
        self._size = [1] * maxnum
        self.rank = [0] * maxnum

         

        rank = 0
        cur = a
        while True:
                 
                self.parent[cur] = self.parent[self.parent[cur]]
                cur = self.parent[cur]
                rank += 1

        ra = self.root(a)
        rb = self.root(b)
             

        self._size[ra] += self._size[rb]
        self.parent[rb] = ra
         

    main()