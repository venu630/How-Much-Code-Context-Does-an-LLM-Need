for n in range(N):
    for i in range(4):
        for j in range(4):
            for k in range(4):
                if dp[n][i][j][k] == 0:
                    continue
                for now in range(4):
                    if now == 0 and i == 1 and j == 2:
                        continue
                    if now == 0 and i == 2 and j == 1:
                        continue
                    if now == 1 and i == 0 and j == 2:
                        continue
                    if now == 0 and j == 1 and k==2:
                        continue
                    if now == 0 and i == 1 and k==2:
                        continue
                    dp[n+1][now][i][j] += dp[n][i][j][k]
                    dp[n+1][now][i][j] %= mod
