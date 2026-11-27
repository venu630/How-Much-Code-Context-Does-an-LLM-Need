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



        w, h = iip()
            

        edge = {}
                edge[x, y] = []

            [MASK]


        old_route = {(0, 0):True}
        que = deque()
        que.append((0, 0, 1))

        fin = False
                print(0)
                

            x, y, depth = que.popleft()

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
        ret.append(iip(listed=listed))
     



    l = len(A)
        m = min(A)
        mx = max(A)
             

                A[i] = m
                A[i] %= m


    idx = bisect_left(sorted_list, target)
         
         


    a = random.randint(0, 9)
        sys.exit()

    time.sleep(_START_TIME + t - time.time())
    sys.exit()



    ret = []
        a, b, c = iip()
        a -= 1
        b -= 1
        ret[a].append((b, c))
        ret[b].append((a, c))
     



        l.sort(key=lambda x: x[index])
         
        l = list(l)
            



    d = {}
            d[i] += 1
            d[i] = 1
     



    
                  
             
                
             
         



     



        startcode = ord(startcode)
           input()



        print("Yes")
        print("No")



        print(i)



    ret = []
        a = []
            a.append(i % 2)
            i //= 2
        ret.append(a)
     


    print(" ".join([str(i) for i in s]))



    print("\n".join([str(i) for i in s]))



    ret = []
            n //= i
            ret.append(i)
            
        ret.append(n)
     



         
         
         
         
    ret = 1
        ret *= i
        ret = ret % mod

    bunbo = 1
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
        pass
     



        



         
                 
                 



    l = left
    r = right
        x = (l + r) // 2
        x = (l + r) / 2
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
        x = (l+r)//2
             
            r = x
            l = x

         
         


        self.parent = list(range(maxnum))
        self._size = [1] * maxnum
        self.rank = [0] * maxnum

         

        rank = 0
        cur = a
                 
                self.parent[cur] = self.parent[self.parent[cur]]
                cur = self.parent[cur]
                rank += 1

        ra = self.root(a)
        rb = self.root(b)
             

        self._size[ra] += self._size[rb]
        self.parent[rb] = ra
         

    main()