    if S[i] == 'o':
        if dp[i-1] == 0:
            dp[i] = 1
        else:
            if i-C-1 >= 0:
                dp[i] = max(dp[i-1],dp[i-C-1]+1)
            else:
                dp[i] = max(dp[i-1],1)
    else:
        dp[i] = dp[i-1]
