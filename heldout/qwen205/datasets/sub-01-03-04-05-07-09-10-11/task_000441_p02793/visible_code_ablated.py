input = sys.stdin.readline
getS=lambda:input().strip()
getN=lambda:int(input())
getList=lambda:list(map(int,input().split()))
getZList=lambda: [int(x)-1for x in input().split()]
INF = float("inf")
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)
    a,b=b,a%b
     
    d=n-1
    d=d// (d&-d)
    L= [2]
        t=d
        y=pow(a,t,n)
        
            y= (y*y)%n
             
            t<<=1
     
    m=1<<n.bit_length()//8
        f=lambda x: (x*x+c)%n
        y,r,q,g=2,1,1,1
            x=y
                y=f(y)
            k=0
                ys=y
                    y=f(y)
                    q=q*abs(x-y)%n
                g=gcd(q,n)
                k+=m
            r<<=1
            g=1
                ys=f(ys)
                g=gcd(abs(x-ys),n)
                 
                 
             
    i=2
    ret= {}
    rhoFlg=0
    [MASK]
    ret[n]=1
    ret= {x:ret[x]for x in sorted(ret)}
     
    n=getN()
    nums=getList()
    d=dict()
        res=primeFactor(num)
                d[k]=v
                d[k]=v
    big=1
        big*=pow(k,v,MOD)
        big%=MOD
    ans=0
        ans+=big*divide(num)
        ans%=MOD
    print(ans)
    n=getN()
        solve()
    
    solve()