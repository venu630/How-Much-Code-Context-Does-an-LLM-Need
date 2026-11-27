sys.setrecursionlimit(10**5)
 
 
  
 
 
 
 
    
    
    
    
    
    
    
         
     
          
             
     
    K,X=LI()
        
        
    
    N=II()
    S=.rstrip()
    ans=0
    [MASK]
    
    
    S=
    S=S[:-1]
    tmp=0
        func=S[-1]
                tmp+=int(func)
                func=S[-2-i]
                func=S[-2-i]+func
        tmp+=int(func)
    
    
         
     
    X=II()
        
        
            
            
        X+=1
    
    N,K=LI()
    R,S,P=LI()
    T=list(.rstrip())
    ans=0
            ans+=P
            ans+=S
            ans+=R
    j=0
    rps=['r','p','s']
                j+=1
                
            T[i]=rps[rps.index(T[i+K])-1]
            j+=1
            
            ans+=P
            ans+=S
            ans+=R
        j+=1
    
    
    N,K=LI()
    A=LI()
    MAX=sum(A)
        
        
    Temp=MAX
    ans=1
        Temp=Temp-A[i]
            ans+=1
            T=Temp+A[i]
            
    Temp=T
    ckeep=N
        c=N-1
        i-=1
        Temp=T
            Temp=Temp-A[c]
                ans+=1
                ans+=i
                ckeep=c
                
                ckeep=c
                
            c-=1
            
        T=T+A[i]
    
    
    N,M=LI()
    A=LI()
    A.sort(reverse=True)
    B=[0]*(N+1)
        B[i]=B[i-1]+A[i-1]
    D=[0]*(2*10**5+1)
        D[A[i]]+=1
        D[i-1]+=D[i]
    l=-1
    r=2*10**5+1
        m=(l+r)//2
        s=0
            s+=D[max(1,m-A[i])]
            l=m
            r=m
    ans=0
    s=0
        v=max(0,r-A[i])
        t=max(0,min(D[v],M-s))
        ans+=B[t]+t*A[i]
        s+=t
    ans+=l*(M-s)
    
    
    N,M=LI()
    value= [0]*M
    power= [0]*M
        a,b=LI()
        value[i]=a
        c=LI()
        L= ['0']*N
            L[k-1]='1'
        bint=''.join(L)
        power[i]=int(bint,2)
    bint=''.join(list(['1']*N))
    dp= [inf]* (int(bint,2)+1)
    t=0
    cost=0
    dp[0]=0
            t=s|power[i]
            cost=dp[s]+value[i]
            dp[t]=min(dp[t],cost)
    if(dp[-1]==inf)else 
    
    N=len(S)
    pass
    B()