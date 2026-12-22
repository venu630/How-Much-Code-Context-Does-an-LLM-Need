sys.setrecursionlimit(10**5)
 
 
  
 
 
 
 
    
    
    
    
    
    
    
    a,b=LI()
        
        
    
    
    n=II()
    p=LI()
            
            
            
    [MASK]
    
    
    n=II()
    a=LI()
    b=LI()
    ans=0
            ans+=b[i]
            
        ans+=a[i]
        b[i]-=a[i]
            ans+=b[i]
            a[i+1]-=b[i]
            
        ans+=a[i+1]
        a[i+1]=0
    
    
    s=S()
    s=s[::-1]
    dp= [[0]*13for _ in range(len(s))]
    remain=1
            dp[0][i]=1
        dp[0][int(s[0])]=1
        remain= (remain*10)%13
        dpi=dp[i]
        dpi1=dp[i-1]
                    dpi[(j+remain*k)%13]+=dpi1[j]
                    dpi[(j+remain*k)%13]%=mod
                dpi[(j+remain*int(s[i]))%13]+=dpi1[j]
    
    
    
    
    B()