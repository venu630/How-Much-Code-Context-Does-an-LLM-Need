        while x>1:
            if x in dp:
                for j in dp[x]:
                    if j in ch:ch[j] += dp[x][j]
                    else: ch[j] = dp[x][j]
                break
            try:
                ch[a1[x]] += 1
            except:
                ch[a1[x]] = 1
            x //= a1[x]
