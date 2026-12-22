        if s is not False:
            for i in range(13):
                idx = (i + kake * s) % 13
                dp[keta][idx] += dp[keta-1][i]

        else:
            for i in range(13):
                for j in range(10):
                    idx = (i + kake * j) % 13
                    dp[keta][idx] += dp[keta-1][i]
                    dp[keta][idx] %= mod
