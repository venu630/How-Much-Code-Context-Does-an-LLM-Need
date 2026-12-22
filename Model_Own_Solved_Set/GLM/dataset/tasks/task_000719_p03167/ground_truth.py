    for i in range(h):
        LOG.debug((dp))
        prev = dp.copy()
        dp = [0] * w
        for j in range(w):
            LOG.debug((i, j, values[i][j]))
            if i + j == 0:
                dp[j] = 1
                continue
            if values[i][j] == "#":
                LOG.debug(("skipped"))
                continue
            if j != 0:
                dp[j] = (dp[j] + dp[j - 1]) % MODULO
            dp[j] = (dp[j] + prev[j]) % MODULO
