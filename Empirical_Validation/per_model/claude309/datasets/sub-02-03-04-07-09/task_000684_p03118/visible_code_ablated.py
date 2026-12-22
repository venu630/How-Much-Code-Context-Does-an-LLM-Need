import sys
import numpy as np



for n in range(1, lim):
    fact[n] = fact[n - 1] * n % MOD
for n in range(lim - 1, 0, -1):
    fact_inv[n - 1] = n * fact_inv[n] % MOD

    F1 = np.zeros_like(F)
    F1[1:] = F[:-1] * inv[1:len(F)] % MOD
     

    F1 = -integrate_poly_0x(F)
    F1[0] -= F1.sum() % MOD
       

    """\int_0^x (ae^{-x} + F(x) + G(x)/e)"""
    F1 = integrate_poly_0x(F)
    G1 = integrate_poly_0x(G)
    F1[0] += a
       

    """\int_x^1 (ae^{-x} + F(x) + G(x)/e)"""
    F1 = integrate_poly_x1(F)
    G1 = integrate_poly_x1(G)
    G1[0] -= a
       

    a, F, G = integrate_x1(a, F, G)
    F[1:] = 0
    G[1:] = 0
    F[0] += a
       

    dp0 = integrate_0x(*dp2)
    dp1 = integrate_x1(*dp2)
    dp2 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
       

    a0, F0, G0 = integrate_01(*dp0)
    a1, F1, G1 = integrate_x1(*dp1)
    dp0 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
    dp1 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
    dp2 = [a0 + a1, F0 + F1, G0 + G1]
       

    a0, F0, G0 = integrate_01(*dp0)
    dp0 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
    dp1 = [a0, F0, G0]
    dp2 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
       

    a, b = 0, 0
    F = F.copy()
    while len(F) > 0:
        a += F[0]
        b -= F.sum() % MOD
        F = F[1:] * np.arange(1, len(F)) % MOD
      

    ans = np.zeros(3, np.int64)
        a += MOD
    ans[0] += a // 2
    ans[2] -= a // 2
    a, b = integrate_poly_01_with_exp(F)
    ans[0] += a
    ans[1] += b
    a, b = integrate_poly_01_with_exp(G)
    ans[1] += a
    ans[2] += b
       

    ans = np.zeros(3, np.int64)

    a, F, G = integrate_01(*dp0)
    ans[0] += a + F[0]
    ans[1] += G[0]
    a, F, G = integrate_01(*dp1)
    ans[0] += a + F[0]
    ans[1] += G[0]
    ans -= integrate_01_with_exp(*dp1)
    ans += integrate_01_with_exp(*dp2)
    ans %= MOD
     

  readline()
            readline()


    dp2[0] = 1
    dp0[0] = -1
    dp0[1][0] = 1
    dp1[0] = 1
[MASK]
print(*get_ans(dp0, dp1, dp2))