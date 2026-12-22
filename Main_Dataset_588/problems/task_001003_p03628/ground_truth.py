        if cur_i == i:
            dp[n] = dp[n-1]
        elif i == j and cur_i == cur_j:
            dp[n] = dp[n-1] * 2
        elif i==j and cur_i != cur_j:
            dp[n] = dp[n-1]
        elif cur_i != cur_j:
            dp[n] = dp[n-1] *3
        else:
            dp[n] = dp[n-1]*2
