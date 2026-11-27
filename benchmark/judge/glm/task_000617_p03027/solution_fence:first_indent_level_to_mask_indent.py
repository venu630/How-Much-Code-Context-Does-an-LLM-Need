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
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    n = I()
    print(180*(n-2))
    return

#B
def B():
    s = S()
    res = 15-len(s)
    k = s.count("o")
    if k+res >= 8:
        print("YES")
    else:
        print("NO")
    return

#C
def C():
    return

#D
def D():
    n = I()
    v = [[] for i in range(n)]
    f = [[0,i] for i in range(n)]
    for i in range(n-1):
        a,b = LI()
        a -= 1
        b -= 1
        v[a].append(b)
        v[b].append(a)
        f[a][0] += 1
        f[b][0] += 1
    f.sort(key = lambda x:-x[0])
    s = f[0][1]
    c = LI()
    c.sort(key = lambda x:-x)
    f[0][0] = c[0]
    q = deque()
    q.append(s)
    bfs = [1 for i in range(n)]
    f.sort(key = lambda x:x[1])
    bfs[s] = 0
    k = 1
    while q:
        x = q.popleft()
        for y in v[x]:
            if bfs[y]:
                bfs[y] = 0
                f[y][0] = c[k]
                k += 1
                q.append(y)
    ans = 0
    q.append(s)
    bfs = [1 for i in range(n)]
    bfs[s] = 0
    while q:
        x = q.popleft()
        for y in v[x]:
            ans += min(f[x][0],f[y][0])
            if bfs[y]:
                bfs[y] = 0
                q.append(y)
    print(ans//2)
    for i, j in f[:-1]:
        print(i,end = " ")
    print(f[-1][0])
    return

#E
def E():
    mod = 1000003
    f = [None for i in range(2*mod+1)]
    f[0] = 1
    for i in range(2*mod):
        f[i+1] = (i+1)*f[i]%mod
    inv_f = [0 for i in range(2*mod+1)]
    inv_f[mod-1] = pow(f[mod-1],mod-2,mod)
    for i in range(mod-1)[::-1]:
        inv_f[i] = inv_f[i+1]*(i+1)%mod
    q = I()
    for _ in range(q):
        x,d,n = LI()
        if x == 0:
            print(0)
            else:
                if d == 0:
                    print(pow(x, n, mod))
                else:
                    # The product is d^n * (x/d) * (x/d + 1) * ... * (x/d + n - 1)
                    # This is d^n * ( (x/d + n - 1)! / (x/d - 1)! )
                    # Let k = x/d. We need to compute d^n * ( (k+n-1)! / (k-1)! ) mod mod
                    # k = x/d. Since x and d are integers, k might not be integer.
                    # The product is x * (x+d) * ... * (x+(n-1)d)
                    # = d^n * (x/d) * (x/d + 1) * ... * (x/d + n - 1)
                    # This is d^n * P(x/d, n) where P is the rising factorial.
                    # P(x/d, n) = (x/d + n - 1)! / (x/d - 1)!
                    # Let k = x/d. We need to compute d^n * ( (k+n-1)! / (k-1)! ) mod mod
                    # If k is an integer, we can use precomputed factorials.
                    # If k is not an integer, the product is 0 mod mod.
                    # Because the product will contain a term that is a multiple of mod.
                    # The terms are x, x+d, ..., x+(n-1)d.
                    # If d is not 0, we can write the terms as d * (x/d), d * (x/d + 1), ...
                    # If x/d is not an integer, then x/d + i is not an integer for any integer i.
                    # So, the product is d^n * (x/d) * (x/d + 1) * ... * (x/d + n - 1).
                    # This is d^n * ( (x/d + n - 1)! / (x/d - 1)! ).
                    # If x/d is not an integer, then (x/d - 1)! is not defined in integers.
                    # However, the product of n consecutive terms in an arithmetic progression
                    # with non-zero common difference d will be 0 mod p if p is prime and
                    # the progression covers a multiple of p.
                    # The terms are x, x+d, ..., x+(n-1)d.
                    # We need to check if any term x + i*d is 0 mod mod.
                    # x + i*d = 0 mod mod => i*d = -x mod mod.
                    # If d is not 0 mod mod, then i = -x * d^{-1} mod mod.
                    # If such an i exists in [0, n-1], then the product is 0.
                    # If d is 0 mod mod, then all terms are x mod mod.
                    # The product is x^n mod mod.
                    # We already handled d=0 above.
                    # So, d is not 0 mod mod.
                    # We need to check if there exists i in [0, n-1] such that x + i*d = 0 mod mod.
                    # i = (-x) * inv(d) mod mod.
                    # Let inv_d = pow(d, mod-2, mod)
                    # i = (-x) * inv_d % mod
                    # We need to check if i is in [0, n-1].
                    # But n can be up to 1e9, so we can't iterate.
                    # We can check if i is in [0, n-1] by checking if i < n.
                    # But i is in [0, mod-1].
                    # So, if n > mod, then there must be a term that is 0 mod mod.
                    # Because the terms are periodic with period mod.
                    # The terms are x, x+d, ..., x+(n-1)d mod mod.
                    # If n > mod, then by the pigeonhole principle, at least two terms are the same.
                    # The difference between two terms is k*d mod mod for some k.
                    # If d is not 0 mod mod, then k*d = 0 mod mod => k = 0 mod mod.
                    # So, the terms are distinct until n > mod.
                    # If n > mod, then there are mod+1 terms, so at least one term is 0 mod mod.
                    # So, if n > mod, the product is 0.
                    # If n <= mod, then we can check if i is in [0, n-1].
                    # i = (-x) * inv_d % mod
                    # if i < n, then the product is 0.
                    # Otherwise, the product is d^n * ( (k+n-1)! / (k-1)! ) mod mod, where k = x/d.
                    # But k must be an integer for this to be non-zero.
                    # So, x must be divisible by d.
                    # Let's check if x % d == 0.
                    # If not, then the product is 0.
                    # If yes, then k = x // d.
                    # The product is d^n * ( (k+n-1)! / (k-1)! ) mod mod.
                    # We can compute this using precomputed factorials.
                    # But k can be up to 1e6, and n up to 1e9.
                    # So, k+n-1 can be up to 1e9 + 1e6, which is too large for precomputation.
                    # We need a different approach.
                    # The product is x * (x+d) * ... * (x+(n-1)d) mod mod.
                    # If d is not 0 mod mod, and x is divisible by d, then let k = x // d.
                    # The product is d^n * k * (k+1) * ... * (k+n-1) mod mod.
                    # This is d^n * ( (k+n-1)! / (k-1)! ) mod mod.
                    # We can compute this as d^n * f[k+n-1] * inv_f[k-1] mod mod.
                    # But k+n-1 can be up to 1e9 + 1e6, which is too large for precomputation.
                    # So, we need to find a way to compute this without precomputing factorials up to 1e9.
                    # We can use the fact that mod is 1e6+3.
                    # If k+n-1 >= mod, then (k+n-1)! is 0 mod mod.
                    # So, the product is 0.
                    # So, we only need to compute the product if k+n-1 < mod.
                    # Otherwise, the product is 0.
                    # So, the steps are:
                    # 1. If d == 0, the product is x^n mod mod.
                    # 2. If d != 0:
                    #    a. If n > mod, the product is 0.
                    #    b. Else:
                    #       i. Check if x % d == 0. If not, the product is 0.
                    #       ii. Else, let k = x // d.
                    #           If k + n - 1 >= mod, the product is 0.
                    #           Else, the product is d^n * f[k+n-1] * inv_f[k-1] mod mod.
                    # But wait, if d is not 0 mod mod, and x is not divisible by d, then the product is 0.
                    # Because the terms are x, x+d, ..., x+(n-1)d.
                    # If x is not divisible by d, then none of the terms are divisible by d.
                    # But the product is d^n * (x/d) * (x/d + 1) * ... * (x/d + n - 1).
                    # If x/d is not an integer, then the product is not an integer.
                    # But the product of integers is an integer.
                    # So, the product must be 0 mod mod.
                    # So, the product is 0 if x is not divisible by d.
                    # So, the steps are:
                    # 1. If d == 0, the product is x^n mod mod.
                    # 2. If d != 0:
                    #    a. If n > mod, the product is 0.
                    #    b. Else:
                    #       i. Check if x % d == 0. If not, the product is 0.
                    #       ii. Else, let k = x // d.
                    #           If k + n - 1 >= mod, the product is 0.
                    #           Else, the product is d^n * f[k+n-1] * inv_f[k-1] mod mod.
                    # But wait, if d is not 0 mod mod, and x is divisible by d, then the product is d^n * (k * (k+1) * ... * (k+n-1)) mod mod.
                    # We can compute this as d^n * f[k+n-1] * inv_f[k-1] mod mod.
                    # But k can be up to 1e6, and n up to 1e6, so k+n-1 can be up to 2e6
    return

#F
def F():
    n = I()
    return

#Solve
if __name__ == "__main__":
    E()
