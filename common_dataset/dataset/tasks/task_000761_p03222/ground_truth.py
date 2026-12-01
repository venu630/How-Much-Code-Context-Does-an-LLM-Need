        for mask in range(max_bit):
            before = 0
            ng = False
            for i in range(W):
                if before&(mask>>i):
                    ng = True
                    break
                before = mask>>i&1
            if ng:
                continue
            for i in range(W):
                if 1&mask>>i:
                    dp[h+1][i]+=dp[h][i+1]                
                    dp[h+1][i+1]+=dp[h][i]
                elif i==0 or not 1&mask>>(i-1):
                    dp[h+1][i]+=dp[h][i]
