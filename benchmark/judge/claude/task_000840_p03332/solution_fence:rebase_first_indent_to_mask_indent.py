import numpy as np
MOD = 998244353

class Factorial:
    def __init__(self, n, mod):
        self.f = [1]
        self.mod = mod
        for j in range(1, n + 1):
            self.f.append(self.f[-1] * j % mod)
        self.i = [pow(self.f[-1], mod - 2, mod)]
        for j in range(n, 0, -1):
            self.i.append(self.i[-1] * j % mod)
        self.i.reverse()
    def factorial(self, j):
        return self.f[j]
    def ifactorial(self, j):
        return self.i[j]
    def comb(self, n, k):
        return self.f[n] * self.i[n - k] % self.mod * self.i[k] % self.mod if n >= k else 0

def gcd(a, b):
    if a > b:
        a, b = b, a
    if b % a == 0:
        return a
    return gcd(b % a, a)

N, A, B, K = map(int, input().split())

if A < B:
    A, B = B, A

# n = 2 * min(K // A + 2, N + 1) + 3
n = min((K + A - 1) // A, N) + 1
lcm = A * B // gcd(A, B)
step = lcm // A

lst = Factorial(N + 1, MOD) #O(N)
N_factrorial = lst.factorial(N)
ilst = np.array(lst.i, dtype = np.int64)

def calc(a, b):
    if a > b:
        a, b = b, a #必ずaのほうが小さくなる
    tmp = 0
    G = min(a, b) #緑色の最大値
    # print ('a=', a, 'b=', b)
    # print ('G=', G)
    if a == b:
        Looking at the code, I need to fill in the `[MASK]` for the case when `a == b`.

        When `a == b`, the arrays used in the `elif` branch would have issues because `ilst[b: b - G - 1: -1]` with `b == a` and `G == min(a,b) == a == b` would give `ilst[a: a - a - 1: -1]` = `ilst[a: -1: -1]` which includes index 0, that's fine.

        Let me trace through the `elif` branch with `a == b`:
        - `G = min(a, b) = a = b`
        - `ilst[a: :-1]` has length `a+1` (indices a, a-1, ..., 0)
        - `ilst[b: b - G - 1: -1]` = `ilst[a: -1: -1]` has length `a+1` (indices a, a-1, ..., 0)
        - `ilst[0: G + 1]` has length `a+1`
        - `ilst[N - a - b: N - a - b + G + 1]` = `ilst[N-2a: N-a+1]` has length `a+1`

        But wait, when `a == b`, `N - a - b = N - 2a`. If `N - 2a >= 0`, the elif branch would work. But the condition is `elif N - a - b >= 0`, so if `a == b` and `N - 2a >= 0`, it would go to elif. The `a == b` case is checked first with `if a == b`.

        So the `if a == b` case needs to handle both `N - 2a >= 0` and `N - 2a < 0`.

        Looking at the elif branch logic for `a == b` when `N - 2a >= 0`, it should work the same way. And for `N - 2a < 0`, similar to the else branch.

        The simplest fix is to just use the same logic as elif/else but handle both sub-cases:

        tmp = 0
        G = a  # since a == b
        if N - 2*a >= 0:
            tmp = sum(((ilst[a::-1] * ilst[a:-1:-1] % MOD) * ilst[0:G+1] % MOD) * ilst[N-2*a:N-a+1] % MOD) % MOD
            tmp *= N_factrorial
        else:
            n2 = 2*a - N
            if n2 > G:
                return 0
            tmp = sum(((ilst[a-n2::-1] * ilst[a-n2:a-G-1:-1] % MOD) * ilst[n2:G+1] % MOD) * ilst[0:N-2*a+G+1] % MOD) % MOD
            tmp *= N_factrorial

        But actually, looking more carefully, when `a == b`, `ilst[b: b-G-1: -1]` = `ilst[a: -1: -1]` which in numpy means from index `a` down to index 0 (inclusive), giving length `a+1`. That's the same as `ilst[a::-1]`. So the elif branch actually works for `a == b` when `N - 2a >= 0`.

        The issue is only when `a == b` and `N - 2a < 0`. Let me write the combined solution:

                if N - 2 * a >= 0:
                    tmp = sum(((ilst[a::-1] * ilst[a::-1] % MOD) * ilst[0:G+1] % MOD) * ilst[N-2*a:N-a+1] % MOD) % MOD
                    tmp *= N_factrorial
                else:
                    n_min = 2 * a - N
                    if n_min > G:
                        return 0
                    tmp = sum(((ilst[a-n_min::-1] * ilst[a-n_min:a-G-1:-1] % MOD) * ilst[n_min:G+1] % MOD) * ilst[0:N-2*a+G+1] % MOD) % MOD
                    tmp *= N_factrorial

                tmp %= MOD
                return tmp

                if N - 2 * a >= 0:
                    tmp = sum(((ilst[a::-1] * ilst[a::-1] % MOD) * ilst[0:G+1] % MOD) * ilst[N-2*a:N-a+1] % MOD) % MOD
                    tmp *= N_factrorial
                else:
                    n_min = 2 * a - N
                    if n_min > G:
                        return 0
                    tmp = sum(((ilst[a-n_min::-1] * ilst[a-n_min:a-G-1:-1] % MOD) * ilst[n_min:G+1] % MOD) * ilst[0:N-2*a+G+1] % MOD) % MOD
                    tmp *= N_factrorial
                tmp %= MOD
                return tmp
    elif N - a - b >= 0:
        # print ('Y')
        # print (ilst[a: : -1])
        # print (ilst[b: b - G - 1: -1])
        # print (ilst[0: G + 1])
        # print (ilst[N - a - b: N - a - b + G + 1])
        tmp = sum(((ilst[a: : -1] * ilst[b: b - G - 1: -1] % MOD) * ilst[0: G + 1] % MOD) * ilst[N - a - b: N - a - b + G + 1] % MOD) % MOD
        tmp *= N_factrorial
    else:
        # print ('N')
        n = a + b - N #少なくともn枚は緑色を作らないとだめ
        # print (n)
        if n > G:
            # print ('&')
            return 0
        # print (n)
        tmp = sum(((ilst[a - n: :-1] * ilst[b - n: b - G - 1: -1] % MOD) * ilst[n: G + 1] % MOD) * ilst[0: N - a - b + G + 1] % MOD) % MOD
        tmp *= N_factrorial
    # print ('tmp=', tmp)
    tmp %= MOD
    return tmp

def count(a, b):
    if a + b > 2 * N:
        return 0
    # print ('to calc')
    return calc(a, b)

def maike_satrt(step):
    for i in range(step):
        if (K - A * i) % B == 0:
            return i

start = maike_satrt(step)
# print (start, n)
ans = 0
for a in range(start, n, step): #Aの数
    if A * a > K:
        break
    # if (K - A * a) % B != 0:
    #     continue
    b = (K - A * a) // B
    # print ('a=', a, 'b=', b)
    ans += count(a, b)
    ans %= MOD

if K == 0:
    print (1)
    exit()

print (ans)
