    for i in range(n):
        for j in range(1, k + 1):
            if i + j < n:
                # dp[i + j][j] = min(dp[i + j][j], dp[i][j] + abs(heights[i] - heights[i + j]))
                val1 = dp[i + j][j]
                val2 = dp[i][0] + abs(heights[i] - heights[i + j])
                if val2 < val1:
                    dp[i + j][j] = val2
                    if dp[i + j][0] > val2:
                        dp[i + j][0] = val2
