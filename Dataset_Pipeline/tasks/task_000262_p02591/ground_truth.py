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
