for i in range(n):
    now = c[i]
    if pre_ind[now] == -inf or pre_ind[now] == i-1:
        dp[i+1]=dp[i]
        if pre_ind[now] == -inf:
            num_ind[now] = dp[i+1]
        pre_ind[now] = i
    else:
        dp[i+1]=dp[i]+num_ind[now]
        num_ind[now] = dp[i+1]
        pre_ind[now] = i
