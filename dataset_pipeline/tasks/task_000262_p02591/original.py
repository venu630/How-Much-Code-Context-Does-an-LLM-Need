import sys
import numpy as np
import numba
from numba import njit, b1, i4, i8, f8

read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

MOD = 1_000_000_007

@njit((i8, i8), cache=True)
def mpow(a, n):
    p = 1
    while n:
        if n & 1:
            p = p * a % MOD
        a = a * a % MOD
        n >>= 1
    return p


@njit((i8, ), cache=True)
def fact_table(N):
    """Compute 0!, 1!, ..., (N-1)! and their inverses modulo MOD. 

    Parameters
    ----------
    N : int
        length of the output array. 

    Returns
    -------
    fact : np.ndarray
        0!, 1!, ..., (N-1)!

    fact_inv : np.ndarray
        inverse of 0!, 1!, ..., (N-1)! modulo MOD. 
    """
    fact = np.empty(N, np.int64)
    fact[0] = 1
    for n in range(1, N):
        fact[n] = n * fact[n - 1] % MOD
    fact_inv = np.empty(N, np.int64)
    fact_inv[N - 1] = mpow(fact[N - 1], MOD - 2)
    for n in range(N - 1, 0, -1):
        fact_inv[n - 1] = fact_inv[n] * n % MOD
    return fact, fact_inv

@njit((i8, i8[:]), cache=True)
def main(H, P):
    fact, fact_inv = fact_table(1 << 20)
    inv = np.zeros(1 << 20, np.int64)
    inv[1:] = fact_inv[1:] * fact[:-1] % MOD
    # 根から v までの積。ただし v は含まない。半開区間で。
    f = np.ones_like(P)
    f_inv = np.ones_like(P)
    g = np.ones_like(P)
    g[0] = 0
    for v in range(2, 1 << H):
        parent = v >> 1
        f[v] = f[parent] * parent % MOD
        f_inv[v] = f_inv[parent] * inv[parent] % MOD
        g[v] = f_inv[v] * f_inv[v] % MOD * inv[v] % MOD
    # 要るところだけ使って巻き戻す
    dp1 = np.zeros(1 << H, np.int64)  # path product の和
    dp2 = np.zeros(1 << H, np.int64)  # path product の2乗和
    ws = np.zeros(1 << H, np.int64)
    ptr = 0
    ans = 0
    for x1 in range(1, 1 << H):
        l, r = x1, x1 + 1
        while 2 * l < 1 << H:
            l, r = 2 * l, 2 * r
        for v in range(l, r):
            pv = f[v] * v % MOD * f_inv[x1] % MOD  # パス[x1,v]の積
            w = P[v]
            pw = pv
            while w:
                pw = pw * w % MOD
                if dp1[w] == 0:
                    ws[ptr] = w
                    ptr += 1
                dp1[w] += pw
                dp2[w] += pw * pw % MOD
                w >>= 1
        for x2 in ws[:ptr]:
            dp1[x2] %= MOD
            dp2[x2] %= MOD
            x = (dp1[x2]**2 - dp2[x2]) % MOD
            x = x * inv[2] % MOD
            coef = (f[x1] * f[x2] % MOD)**2 % MOD
            x = x * coef % MOD
            p1, p2 = x1 >> 1, x2 >> 1
            coef = g[x1] * g[x2] % MOD
            coef -= g[p1] * g[x2] % MOD
            coef -= g[x1] * g[p2] % MOD
            coef += g[p1] * g[p2] % MOD
            coef %= MOD
            ans += coef * x % MOD
        for x2 in ws[:ptr]:
            dp1[x2] = 0
            dp2[x2] = 0
        ptr = 0
    return ans % MOD

H = int(readline())
P = np.zeros(1 << H, np.int64)
P[1 << H - 1:] = (np.array(read().split(), np.int64) - 1) | 1 << H - 1

print(main(H, P))