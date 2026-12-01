    for i in range(N):
        dp_next = [0] * (total+1)
        for j in range(total+1):
            if dp[j] >= 1:
                dp_next[j] = max(dp[j], dp_next[j])
                if j + A[i] <= total:
                    dp_next[j+A[i]] = dp[j+A[i]]
                    dp_next[j+A[i]] += dp[j]
                # print(i, j, dp_next, dp[j])
        # print(i, dp_next)
        dp = dp_next
