mod = 10 ** 9 + 7
mod2 = 2 ** 61 + 1
from collections import deque
import heapq
import time
from bisect import bisect_left, insort_left, bisect_right
import sys
import random
import itertools

input = sys.stdin.readline
_NUMINT_ALL = list(range(10))
_START_TIME = time.time()
INDEX_KETA = 10**12

    ans = solve()

    if ans is True or ans is False:
        YesNo(ans)
    elif ans is None:
        

    if isinstance(ans, tuple):
        split_print_space(ans)
    else:
        print(ans)



    while True:
        w, h = iip()
        if (w, h) == (0, 0):
            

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
            if not que:
                print(0)
                

            x, y, depth = que.popleft()

            for x_target, y_target in edge[x, y]:
                if (x_target, y_target) == (w-1, h-1):
                    print(depth+1)
                    fin = True
                    

                if (x_target, y_target) in old_route:
                    
                old_route[x_target, y_target] = True
                que.append((x_target, y_target, depth+1))

            if fin:
                

















     



    d = input().rstrip("\n").split()
    try:
        ret = [int(i) for i in d]
    except:
        ret = [int(i) if i in _NUMINT_ALL else i for i in d]
        if len(ret) == 1 and listed is False:
             

    if len(ret) == 1 and not listed:
         
     


    if isinstance(l, list):
        l = l[0] 
    ret = []
    for i in range(l):
        ret.append(iip(listed=listed))
     



    l = len(A)
    while True:
        m = min(A)
        mx = max(A)
        if m == mx:
             

        for i in range(l):
            if A[i] % m == 0:
                A[i] = m
            else:
                A[i] %= m


    idx = bisect_left(sorted_list, target)
    if idx != len(sorted_list) and sorted_list[idx] == target:
         
    else:
         


    a = random.randint(0, 9)
    if a == 9:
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
     



    if isinstance(l, list):
        l.sort(key=lambda x: x[index])
         
    else:
        l = list(l)
            



    d = {}
    for i in l:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
     



    if index >= len(l):                      
        if default == "exception":
                  
        else:
             
    elif index < 0:
        if default == "exception":
                
        else:
             
    else:
         



     



    if isinstance(startcode, str):
        startcode = ord(startcode)
           input()



    if s:
        print("Yes")
    else:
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
        if i > n:
            
    if n != 1:
        ret.append(n)
     



    if n <= 0:
         
    if r == 0:
         
    if r < 0:
         
    if r == 1:
         
    ret = 1
    for i in range(n - r + 1, n + 1):
        ret *= i
        ret = ret % mod

    bunbo = 1
    for i in range(1, r + 1):
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
    if test:
        pass
     



        



    if p == 0:
         
    if p % 2 == 0:
                 
    if p % 2 == 1:
                 



    l = left
    r = right
    if seido == 1:
        x = (l + r) // 2
    else:
        x = (l + r) / 2
    while r-l > seido:
        if seido == 1:
            x = (l + r) // 2
        else:
            x = (l + r) / 2
        if func(x) == target:
            if side == "left":
                r=x
            else:
                l=x


        elif func(x) > target:
            r = x
        else:
            l = x

    if side == "left" and func(r) == target:
         
    elif side != "left" and func(l) == target:
         
    elif side == "left":
         
    else:
         



    if not isinstance(list_, list):
        list_ = list(list_)

    l = 0
    r = len(list_)
    x = (l + r) // 2
    while r-l > 1:
        x = (l+r)//2
        if list_[x] == target:
             
        elif list_[x] > target:
            r = x
        else:
            l = x

    if side == "left" or list_[x] == target:
         
    else:
         


        self.parent = list(range(maxnum))
        self._size = [1] * maxnum
        self.rank = [0] * maxnum

         

        rank = 0
        cur = a
        while True:
            if self.parent[cur] == cur:
                 
            else:
                self.parent[cur] = self.parent[self.parent[cur]]
                cur = self.parent[cur]
                rank += 1

        ra = self.root(a)
        rb = self.root(b)
        if ra == rb:
             

        self._size[ra] += self._size[rb]
        self.parent[rb] = ra
         

if __name__ == "__main__":
    main()