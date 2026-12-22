        for j in range(K + 1):
            # v = 0
            # for k in range(XS[i] + 1):
            #     if j - k < 0:
            #         break
            #     v += table[j - k]
            #     v %= MOD
            v = accum[j]
            k = j - XS[i] - 1
            if k >= 0:
                v -= accum[k]

            newtable[j] = v % MOD
