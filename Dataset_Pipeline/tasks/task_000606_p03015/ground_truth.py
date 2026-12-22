    for i in range(N):
        for less in range(2):
            if(less):
                dp[i+1][less] += dp[i][less] * 3
            else:
                if(S[i]=="1"):
                    dp[i+1][1] += dp[i][less] # 0 0
                    dp[i+1][0] += dp[i][less] * 2 # 1 0
                else:
                    dp[i+1][0] += dp[i][less] # 0 0
