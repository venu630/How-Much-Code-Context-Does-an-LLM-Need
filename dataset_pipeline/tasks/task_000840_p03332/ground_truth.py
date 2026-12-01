        if N - a - b >= 0:
            tmp = sum(((ilst[a: : -1] * ilst[b:: -1] % MOD) * ilst[0: G + 1] % MOD) * ilst[N - a - b: N - a - b + G + 1] % MOD) % MOD
            tmp *= N_factrorial
        else:
            n = N - a - b
            if n < 0:
                return 0
            # print (n)
            tmp = sum(((ilst[a - n: :-1] * ilst[b - n: : -1] % MOD) * ilst[n: G + 1] % MOD) * ilst[0: N - a - b + G + 1] % MOD) % MOD
            tmp *= N_factrorial
