    for i in range(1,N):
        while(lb<i and S[i+1]-S[lb+1]>=B):
            lb += 1
        dp[i+1] = Seg_sum.query(0,lb+1)
        Seg_sum.update(i+1,dp[i+1])
        #dp[i+1] = sum(dp[:lb+1])
        if S[i+1]-S[i]<A:
            for a in range(la,i):
                Seg_sum.update(a,0)
                dp[a] = 0
            la = i-1
