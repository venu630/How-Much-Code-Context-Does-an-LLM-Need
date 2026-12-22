sys.setrecursionlimit(10**5)
 input()
 input()
  input()
 input()
 input()
 input()
 input()
    
    
    
    
    
    
    
    a,b=LI()
    if (a + b) % 2:
        print("IMPOSSIBLE")
        
    print((a + b) // 2)
    
    n=II()
    p=LI()
        if p[j] > p[j + 1]:
            
        else:
            print("YES")
            
    [MASK]
    print("NO")
    
    n=II()
    a=LI()
    b=LI()
    ans=0
        if a[i] >= b[i]:
            ans+=b[i]
            
        ans+=a[i]
        b[i]-=a[i]
        if a[i + 1] >= b[i]:
            ans+=b[i]
            a[i+1]-=b[i]
            
        ans+=a[i+1]
        a[i+1]=0
    print(ans)
    
    s=S()
    s=s[::-1]
    dp= [[0]*13for _ in range(len(s))]
    remain=1
    if s[0] == "?":
            dp[0][i]=1
    else:
        dp[0][int(s[0])]=1
        remain= (remain*10)%13
        dpi=dp[i]
        dpi1=dp[i-1]
        if s[i] == "?":
                    dpi[(j+remain*k)%13]+=dpi1[j]
                    dpi[(j+remain*k)%13]%=mod
        else:
                dpi[(j+remain*int(s[i]))%13]+=dpi1[j]
    print(dp[-1][5])
    
    
    
if __name__ == '__main__':
    B()