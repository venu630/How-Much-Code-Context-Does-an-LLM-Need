    for i in range(n):
        
        if dp[i]:
            ans += 3

        elif flg:
            flg = 0
            ans += 3

        else:
            ans += 1
