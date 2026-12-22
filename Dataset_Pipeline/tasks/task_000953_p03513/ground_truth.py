        while t:
            t = (t - 1) & s
            if not t & 2:
                continue
            # s の中の辺を使ったときに、ちょうど可動域が t に一致する場合を求める
            y = dp3[t]
            e1 = dp1[s ^ t]  # 自由に決める
            e2 = dp1[s] - dp1[t] - e1  # 内向きに決めるしかない
            y = y * pow2[e1] % MOD
            x -= y
