    N = I()
    ans = 0
    print(ans)
    

    ans = 0
    print(ans)
    

    ans = 0
    print(ans)
    

    ans = 0
    print(ans)
    

            self.size = n
            self.tree = [0] * (n + 1)
            

            s = 0
            while i > 0:
                s += self.tree[i]
                i -= i & -i
             

            while i <= self.size:
                self.tree[i] += x
                i += i & -i
            

            i = 0
            s = 0
            step = 1 << ((self.size).bit_length() - 1)
            while step:
                    i += step
                    s += self.tree[i]
                step >>= 1
               

                 

    N = I()
    P = LI()
    Order = [[i+1] for i in range(N)]
    for i,p in enumerate(P):
        Order[i].append(p)
    Order.sort(key=lambda x:x[1],reverse=True)
    ans = 0
    bit = Bit(N+2)

    for i,p in Order:
        L = bit.sum(i)
        R = bit.sum(N)-L
        bit.add(i)
        l0, l1, r0, r1 = 0, 0, N+1, N+1
            l0 = bit.search(L-1)
            l1 = bit.search(L)
            r0 = bit.search(L+2)
            r1 = bit.search(L+3)
        cnt = 0
            cnt += (l1-l0)*(r0-i)
            cnt += (i-l1)*(r1-r0)
        ans += cnt * p
    print(ans)
    

        used = [False] * (1<<N)
        used[0] = True
        for n in range(N):
            cur = deque()
            rem = 1<<n
            [MASK]
                 
         
    N = I()
    S = LI()
    S.sort(reverse=True)
    ans = bfs(N,S)
    print(ans)
    


import sys,copy,bisect,itertools,heapq,math
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
global mod,mod2,inf,alphabet

    examF()

"""
5
4 3 5 3 1 2 7 8 7 4 6 3 7 2 3 6 2 7 3 2 6 7 3 4 6 6 3 4 2 5 2 3

"""