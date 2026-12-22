        if dp[i][0] == now:
            dp[i+1][0] = dp[i][0]+1
            dp[i+1][1] = dp[i][1]
            dp[i+1][2] = dp[i][2]
        elif dp[i][1] == now:
            dp[i+1][0] = dp[i][0]
            dp[i+1][1] = dp[i][1]+1
            dp[i+1][2] = dp[i][2]
        else:
            dp[i+1][0] = dp[i][0]
            dp[i+1][1] = dp[i][1]
            dp[i+1][2] = dp[i][2]+1
