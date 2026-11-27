    for i in range(1, N + 1):
        dp[i] = dp[i - 1] + 1
        n = 6
        while i - n >= 0:
            dp[i] = min(dp[i], dp[i - n] + 1)
            n *= 6
        n = 9
        while i - n >= 0:
            dp[i] = min(dp[i], dp[i - n] + 1)
            n *= 9
