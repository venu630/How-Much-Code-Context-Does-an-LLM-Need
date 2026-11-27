sys.setrecursionlimit(10**5)
 input()
 input()
  input()
 input()
 input()
 input()
 input()
    
    
    
    
    
    
    
         
     
          
    S=input()
    S.rstrip('\n')
    K=II()
    i=0
    ans=0
    A=1
    [MASK]
    print(ans*K)
    
    N,K=map(int,input().split())
    h=LI()
    count=0
    for i in h:
            count+=1
            
    print(count)
    
    N=II()
    A=LI()
    J= [0]*N
    for i, n in enumerate(A):
        J[n-1]=i+1
    for s in J:
        print(s, end=" ")
    
    A,B=map(int,input().split())
    g=gcd(A,B)
    sq=int(sqrt(g))+2
    ans=1
    for i in range(2, sq):
            ans+=1
        while g % i == 0:
            g/=i
            
            ans+=1
    print(ans)
    
    N,M=LI()
    bit_max=1<<N
    dp= [[inf for i in range(bit_max)]for j in range(M+1)]
    dp[0][0]=0
    for i in range(M):
        a,b=LI()
        c=LI()
        bit=0
        for d in c:
            bit|=1<< (d-1)
        for w in range(bit_max):
            t=w|bit
            cost=dp[i][w]+a
            dp[i+1][t]=min(dp[i+1][t],cost)
            dp[i+1][w]=min(dp[i][w],dp[i+1][w])
    print(-1)if dp[-1][-1]==inf else print(dp[-1][-1])
    
    N,M=LI()
    value= [0]*M
    power= [0]*M
    for i in range(M):
        a,b=LI()
        value[i]=a
        c=LI()
        L= ['0']*N
        for k in c:
            L[k-1]='1'
        bint=''.join(L)
        power[i]=int(bint,2)
    bint=''.join(list(['1']*N))
    dp= [inf]* (int(bint,2)+1)
    t=0
    cost=0
    dp[0]=0
    for s in range(int(bint, 2) + 1):
        for i in range(M):
            t=s|power[i]
            cost=dp[s]+value[i]
            dp[t]=min(dp[t],cost)
    print(-1)if(dp[-1]==inf)else print(dp[-1])
    
    vowels="AIUEO"
    count=0
    consonants=0
    newC= []
    newV= []
    for i in S[:-1]:
            count+=1
            newV.append(i)
            consonants+=1
            newC.append(i)
         
    a=math.factorial(len(set(newC)))*math.factorial(len(set(newV)))
     
    pass
    A()