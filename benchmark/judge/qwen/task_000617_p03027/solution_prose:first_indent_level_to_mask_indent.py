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
        if x == 0:
            print(0)
        elif d == 0:
            print(pow(x, n, mod))
        else:
            # Normalize to avoid large numbers
            x %= mod
            d %= mod
            # If any term is 0 mod mod, product is 0
            # Find if there exists k in [0, n-1] such that (x + k*d) % mod == 0
            if d == 0:
                continue  # already handled above
            # Solve x + k*d ≡ 0 (mod mod) => k ≡ -x * d^{-1} (mod mod)
            d_inv = pow(d, mod-2, mod)
            k0 = (-x) * d_inv % mod
            if k0 < n:
                print(0)
            else:
                # Product = d^n * (x/d) * (x/d + 1) * ... * (x/d + n - 1) = d^n * P(x/d, n)
                # where P(a, n) = a*(a+1)*...*(a+n-1) = gamma(a+n)/gamma(a)
                # But since we're working mod prime, use factorial relation:
                # P(a, n) = (a+n-1)! / (a-1)! for integer a, but a may not be integer
                # Instead, use: product_{i=0}^{n-1} (x + i*d) = d^n * product_{i=0}^{n-1} (x/d + i)
                # Let a = x * d^{-1} mod mod, then product = d^n * (a * (a+1) * ... * (a+n-1)) mod mod
                a = x * d_inv % mod
                # Product = d^n * (a)_{n} where (a)_{n} is rising factorial
                # (a)_{n} = gamma(a+n)/gamma(a) but mod prime we can use:
                # If n >= mod, then the product includes all residues mod mod, so if a not integer? 
                # Actually, since mod is prime, and we're computing product of n consecutive terms in arithmetic progression mod mod
                # We can use: product = d^n * (fact[a+n-1] * inv_fact[a-1]) % mod if a >= 1 and a+n-1 < mod
                # But a can be any value in [0, mod-1], and n can be huge (up to 1e9)
                # Better approach: 
                # If n >= mod, then the sequence x, x+d, ..., x+(n-1)d mod mod will cover all residues in some arithmetic progression
                # Since d != 0 mod mod, it's a complete residue system if n >= mod? Not exactly: it cycles with period mod
                # So if n >= mod, then the product includes 0 mod mod (since it hits every residue exactly once in mod steps), so product = 0
                # But wait: we already checked if any term is 0, so if k0 < n then product=0, else k0 >= n, so no zero term
                # So now we know 0 <= k0 < mod and k0 >= n, so n <= k0 < mod
                # Therefore n < mod (since k0 < mod), so n is at most mod-1
                # So we can compute the product directly as:
                # product = d^n * (a * (a+1) * ... * (a+n-1)) mod mod
                # But a can be large, but n < mod, so we can compute the product in O(n) time? But n can be up to 1e9, so O(n) is too slow
                # Alternative: use the fact that (a)_{n} = gamma(a+n)/gamma(a) but mod prime we use:
                # (a)_{n} = fact[a+n-1] * inv_fact[a-1] % mod if a is integer and a >= 1
                # But a is computed mod mod, and may not be integer in the usual sense, but in the field GF(mod), it's just a number
                # Actually, in GF(mod), the rising factorial can be expressed using factorials only when a is a non-negative integer less than mod
                # Since a = x * d^{-1} mod mod, and x,d in [0,mod-1], a is in [0,mod-1]
                # If a == 0, then the first term is 0, but we already handled zero terms (k0=0 < n would have been caught, so if a==0 then k0=0, so we shouldn't be here)
                # So a != 0, and since k0 >= n, and k0 = (-x)*d^{-1} mod mod = (mod - a) mod mod? Let's check:
                # x + k*d ≡ 0 => k ≡ -x * d^{-1} ≡ -a mod mod, so k0 = (-a) mod mod = mod - a if a != 0
                # So k0 = mod - a (if a != 0), and we have k0 >= n => mod - a >= n => a <= mod - n
                # Therefore a + n - 1 <= mod - 1, so a + n - 1 < mod
                # So we can compute:
                # rising_factorial = fact[a + n - 1] * inv_fact[a - 1] % mod
                # But a is in [1, mod - n] (since a != 0 and a <= mod - n)
                # However, note: a could be 0? But if a==0, then x=0, which we handled at the beginning.
                # So a is in [1, mod-1] and a + n - 1 < mod
                # But wait: what if a=0? We have x=0, handled above. So a != 0.
                # However, note: if x=0, we print 0 and continue. So in this branch, x != 0, but a = x * d^{-1} mod mod could be 0 only if x=0, which is excluded.
                # So a is in [1, mod-1]
                # But note: if a is integer in [1, mod-1], and n < mod - a + 1, then a+n-1 < mod
                # So we can use:
                # product = pow(d, n, mod) * fact[a + n - 1] % mod * inv_fact[a - 1] % mod
                # However, note: a is computed mod mod, but as an integer in [0, mod-1], so we can use it as index.
                # But: a might be 0? We have x != 0, but if x is multiple of mod? But x in [0, mod-1], so x=0 is handled, so a != 0.
                # So:
                # rising = fact[a + n - 1] * inv_f[a - 1] % mod   # note: inv_f is inv_fact
                # But wait: our inv_f array is defined for indices up to 2*mod, and a+n-1 < mod (as established), so a+n-1 <= mod-1 < 2*mod, so safe.
                # However, note: a is in [1, mod-1], n can be large but we have n <= k0 = mod - a, so n <= mod - a => a + n <= mod => a + n - 1 <= mod - 1
                # So:
                # rising = f[a + n - 1] * inv_f[a - 1] % mod
                # Then answer = pow(d, n, mod) * rising % mod
                # But note: if d==0, handled above, so d != 0, so d_inv exists.
                # However, what if d % mod == 0? But d in [0, mod-1], so d==0 handled above. So d != 0 mod mod.
                # So:
                if a == 0:
                    # This should not happen because x != 0 and d != 0, but if x % mod == 0 then a=0, but x=0 handled above.
                    # So skip
                    print(0)
                else:
                    # Since we know no term is zero, and n < mod - a + 1, so a+n-1 < mod
                    rising = f[a + n - 1] * inv_f[a - 1] % mod
                    ans = pow(d, n, mod) * rising % mod
                    print(ans)
    return

#F
def F():
    n = I()
    return

#Solve
if __name__ == "__main__":
    E()
