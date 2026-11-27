#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS():return list(map(list, sys.stdin.readline().split()))
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
    return l
def LIR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
    return l
def SR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
    return l
def LSR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = SR()
    return l
mod = 1000000007

#A
def A():
    s = S()
    t = S()
    if s+t == t[::-1]+s[::-1]:
        print("YES")
    else:
        print("NO")

#B
def B():
    n = I()
    for i in range(int(n**0.5)+2)[::-1]:
        if i*i <= n:
            print(i*i)
            quit()
#C
def C():
    n = I()
    a = LI()
    b = LI()
    c = LI()
    q = [0 for i in range(n)]
    ans = 0
    a.sort()
    b.sort()
    c.sort()
    for i in range(n):
        j = bisect.bisect_left(a,b[i])
        q[i] = j
    for i in range(n-1):
        q[i+1] += q[i]
    q.insert(0,0)
    for i in range(n):
        j = bisect.bisect_left(b,c[i])
        ans += q[j]
    print(ans)
#D
def D():
    def f(n):
        l = n
        ans = 0
        while l > 0:
            ans += l%10
            l //= 10
        return ans
    k = I()
    l = [9,99,999,9999,99999]
    for i in l[::-1]:
        if k%i == 0:
            print(int(math.log(i+1,10))*9)
            quit()
    l = [3,33,333,3333,33333]
    for i in l[::-1]:
        if k%i == 0:
            print(int(math.log(i,10)+1)*3)
            quit()

    ans = 1
    i = 2
    a = k
    if k == 1:
        print(1)
        quit()
    while i * i <= a:
        if a % i == 0:
            cnt = 0
            while a % i == 0:
                a //= i
                cnt += 1
            if i == 2 or i == 5:
                ans = max(ans, cnt)
            else:
                # Find smallest multiple of i with digit sum <= 9*cnt
                # Use BFS on remainders modulo i
                dist = [10**9] * i
                q = deque()
                for d in range(1, 10):
                    r = d % i
                    if r == 0:
                        ans = min(ans, d)
                        break
                    if dist[r] > d:
                        dist[r] = d
                        q.append((r, d))
                while q:
                    r, s = q.popleft()
                    if r == 0:
                        ans = min(ans, s)
                        break
                    for d in range(10):
                        nr = (r * 10 + d) % i
                        ns = s + d
                        if ns < dist[nr]:
                            dist[nr] = ns
                            q.append((nr, ns))
                if a == 1:
                    break
        i += 1
    if a > 1:
        i = a
        if i == 2 or i == 5:
            ans = max(ans, 1)
        else:
            dist = [10**9] * i
            q = deque()
            for d in range(1, 10):
                r = d % i
                if r == 0:
                    ans = min(ans, d)
                    break
                if dist[r] > d:
                    dist[r] = d
                    q.append((r, d))
            while q:
                r, s = q.popleft()
                if r == 0:
                    ans = min(ans, s)
                    break
                for d in range(10):
                    nr = (r * 10 + d) % i
                    ns = s + d
                    if ns < dist[nr]:
                        dist[nr] = ns
                        q.append((nr, ns))
    print(ans)

#E
def E():
    return

#F
def F():
    return

#G
def G():
    return

#H
def H():
    return

#Solve
if __name__ == "__main__":
    D()
