sys.setrecursionlimit(10**5)
 
 
  
 
 
 
 
    
    
    
    
    
    
    
    a,b=LI()
    
    
    n=II()
    s=S()
    ans=0
        s1=list(set(s[i:]))
        s2=list(set(s[:i]))
        b=0
            b+=si in s2
        ans=max(ans,b)
    
    
    n=II()
    s=S()
    dp= [0for i in range(n)]
            dp[num]=dp[num-1]+1
            dp[num]=dp[num-1]
    ans=float("INF")
    a=max(dp)
        ans=min(ans,a-dp[i]+i-dp[i]+ (s[i]=="E"))
    
    
    n=II()
    a=LI()
    bitlength=len(bin(max(a)))-2
    a=list(map(lambda x:bin(x)[:1:-1],a))
    cumulativebit= [[0]*bitlength for i in range(n)]
            cumulativebit[i][bi]+=cumulativebit[i-1][bi]+ (0if len(a[i])<=bi else 1if int(a[i][bi])else 0)
    r=0
    ans=0
    [MASK]
    
    
    D()