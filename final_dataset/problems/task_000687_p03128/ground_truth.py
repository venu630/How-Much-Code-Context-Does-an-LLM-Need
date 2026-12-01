            if i-f[j] >= 0 and dp[i-f[j]] != None:
                if dp[i] == None:
                    dp[i] = dp[i-f[j]]+[j]
                    dp[i].sort(reverse = True)
                elif len(dp[i]) < len(dp[i-f[j]])+1:
                    dp[i] = dp[i-f[j]]+[j]
                    dp[i].sort(reverse = True)
                elif len(dp[i]) == len(dp[i-f[j]])+1:
                    d = dp[i-f[j]]+[j]
                    d.sort(reverse = True)
                    if dp[i] < d:
                        dp[i] = d
