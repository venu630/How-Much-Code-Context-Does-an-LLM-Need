    for i in range(2, N+1):
        a = dp[i-1]
        b = dp[i-2]

        if dp[i] is False:
            continue

        if a is False:
            a = 0
        if b is False:
            b = 0

        dp[i] = (a+b) % mod
