import sys
import numpy as np

read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

MOD = 1_000_000_007

lim = 1 << 10
fact = np.ones(lim, np.int64)
for n in range(1, lim):
    fact[n] = fact[n - 1] * n % MOD
fact_inv = np.ones(lim, np.int64)
fact_inv[-1] = pow(int(fact[-1]), MOD - 2, MOD)
for n in range(lim - 1, 0, -1):
    fact_inv[n - 1] = n * fact_inv[n] % MOD
inv = np.zeros(lim, np.int64)
inv[1:] = fact[:-1] * fact_inv[1:] % MOD

# ... 











def integrate_01_with_exp(a, F, G):
    # int_0^1 e^{-x}(ae^{-x}+F(x)+G(x)/e) = a + b/e +c/e^2の計算
    ans = np.zeros(3, np.int64)
    if a & 1:
        a += MOD
    ans[0] += a // 2
    ans[2] -= a // 2
    a, b = integrate_poly_01_with_exp(F)
    ans[0] += a
    ans[1] += b
    a, b = integrate_poly_01_with_exp(G)
    ans[1] += a
    ans[2] += b
    return ans % MOD


 
def get_ans(dp0, dp1, dp2):
    ans = np.zeros(3, np.int64)
 

    # ... 

    return ans
 

N = int(readline())
S = [1 if x == 'X' else 0 for x in readline().rstrip().decode()]
N += 10
 

    # ... 

if S[0] == 1:
    dp2[0] = 1
else:
    dp0[0] = -1
    dp0[1][0] = 1
    dp1[0] = 1
[MASK]

print(*get_ans(dp0, dp1, dp2))