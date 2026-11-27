for i in range(N):
    if S[i] == 2:
        # 青を使う
        dp[i + 1][1:] += dp[i][:-1]
        # 赤を使う
        dp[i + 1][2:i + 2] += dp[i][:i]
    if S[i] == 1:
        # 青を使う
        dp[i + 1] += dp[i]
        # 赤を使う
        dp[i + 1][1:] += dp[i][:-1]
    if S[i] == 0:
        # 青を使う
        dp[i + 1][:-1] += dp[i][1:]
        # 赤を使う
        dp[i + 1] += dp[i]
    dp[i + 1] %= MOD
