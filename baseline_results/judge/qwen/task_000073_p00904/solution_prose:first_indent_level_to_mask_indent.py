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
    for i in range(n):l[i] = LS()
    return l
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    n,m = LI()
    e = IR(m)
    f = [0 for i in range(n+1)]
    ans = [None for i in range(n)]
    i = m-1
    while i >= 0:
        if not f[e[i]]:
            f[e[i]] = 1
        else:
            e.pop(i)
        i -= 1
    ans[:len(e)] = e[::-1]
    k = sum(f)
    for i in range(1,n+1):
        if not f[i]:
            ans[k] = i
            k += 1
    for i in ans:
        print(i)
    return

#B
def B():
    def mul(a,b):
        return (a[0]*b[0]-a[1]*b[1])**2+(a[0]*b[1]+a[1]*b[0])**2
    def factorize(n):
        if n < 4:
            return []
        i = 2
        res = []
        while i**2 < n:
            if n%i == 0:
                res.append(i)
            i += 1
        return res
    q = I()
    power = [i**2 for i in range(1000000)]
    f = defaultdict(lambda : 0)
    for i in power:
        f[i] = 1
    for _ in range(q):
        a,b = LI()
        k = mul((a,b),(a,b))
        fa = factorize(k)
        ans = None
        # Count the number of divisors of the Ginkgo number <a, b>
        # A Ginkgo number <m, n> is a divisor of <a, b> iff m^2 + n^2 divides a^2 + b^2
        # and (m*a + n*b) % (m^2 + n^2) == 0 and (m*b - n*a) % (m^2 + n^2) == 0
        # But we can use the fact that the norm multiplies: if <m,n> * <x,y> = <a,b>,
        # then (m^2+n^2)(x^2+y^2) = a^2+b^2
        
        norm = a*a + b*b
        # The number of divisors of a Ginkgo number <a,b> equals the number of ways to write
        # norm = d1 * d2 where d1 = m^2 + n^2 for some integers m,n, and for each such d1,
        # the number of representations of d1 as m^2+n^2
        
        # However, the problem states that a Ginkgo number is prime if it has exactly 8 divisors
        # and norm > 1
        
        # From the theory: the number of divisors of <a,b> is 4 * (d1 - d2 + d3 - ...) where
        # di are divisors of norm congruent to i mod 4, but actually for Gaussian integers:
        # The number of Gaussian integer divisors (up to units) relates to the factorization
        
        # Actually, for Ginkgo numbers (which correspond to Gaussian integers), the number of
        # divisors (including associates) is 4 times the number of divisors in the Gaussian integers
        # up to units. But the problem counts all 8 special divisors explicitly.
        
        # Simpler approach: iterate over all possible m,n such that m^2+n^2 <= norm
        # and check if <m,n> divides <a,b>
        
        count = 0
        # The divisors come in groups of 8 (unless norm=1, but norm>1 here)
        # We'll count all divisors <m,n> such that m^2+n^2 divides norm
        # and the divisibility condition holds
        
        # Since norm < 20000, we can iterate m from -sqrt(norm) to sqrt(norm)
        limit = int(math.isqrt(norm)) + 1
        for m_val in range(-limit, limit+1):
            for n_val in range(-limit, limit+1):
                d = m_val*m_val + n_val*n_val
                if d == 0:
                    continue
                if norm % d != 0:
                    continue
                # Check if <m_val, n_val> divides <a, b>
                # Condition: m_val*a + n_val*b must be divisible by d
                # and m_val*b - n_val*a must be divisible by d
                if (m_val*a + n_val*b) % d == 0 and (m_val*b - n_val*a) % d == 0:
                    count += 1
        
        # According to the problem, if norm > 1 and count == 8, then it's prime
        if count == 8:
            ans = "P"
        else:
            ans = "C"
        if ans == None:
            print("P")
        else:
            print("C")
    return

#C
def C():
    return

#D
def D():
    return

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

#I
def I_():
    return

#J
def J():
    return

#Solve
if __name__ == "__main__":
    B()

