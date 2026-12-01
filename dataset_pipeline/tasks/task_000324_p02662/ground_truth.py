    for i in range(1, n + 1):
        a = A[i - 1]
        for j in range(s + 1):
            dp[i][j] += cnt_num[j].query(0, i)
            if a + j > s:
                continue
            dp[i][a + j] += cnt_num[j].query(0, i)
            dp[i][a + j] %= mod
        for k in range(s + 1):
            cnt_num[k].update(i, dp[i][k])
