    N=I()
    ans=0
    
    
         
         
        n=len(points)
        points.sort()
        size_convex_hull=0
        ch= []
                v_cur=sub(ch[-1],ch[-2])
                v_new=sub(points[i],ch[-2])
                    
                size_convex_hull-=1
                ch.pop()
            ch.append(points[i])
            size_convex_hull+=1
        t=size_convex_hull
        [MASK]
         
        a1=p1[0]-p[0];a2=p1[1]-p[1]
        b1=p2[0]-p[0];b2=p2[1]-p[1]
         
    N=I()
    P= [[]for _ in range(N)]
    D=defaultdict(int)
        x,y=LI()
        P[i]= (x,y)
        D[(x,y)]=i
    C=get_convex_hull(P)
    ans= [0]*N
            ans[D[c]]=0.5
            
        
        cur=calc_deg(c,C[i-1],C[i-N+2])
        ans[D[c]]= (math.pi-math.acos(cur))/(math.pi*2)
        
    
    ans=0
    
    
    S=SI()
    N=len(S)
    K=I()
    dp= [[[0for _ in range(K+1)]for _ in range(N)]for _ in range(N)]
            dp[i][i][j]=1
                    dp[l][r][k]=dp[l+1][r-1][k]+2
                        dp[l][r][k]=max(dp[l+1][r][k],dp[l][r-1][k],dp[l+1][r-1][k-1]+2)
                        dp[l][r][k]=max(dp[l+1][r][k],dp[l][r-1][k])
    ans=max(dp[0][-1])
    
    
    ans=0
    
    
    ans=0
    
    
    i=I()
    li=LI()
    lsi=LSI()
    si=LS()
    
    
    
    
    
 
 
 
 
 
 
 
global mod,mod2,inf,alphabet,_ep
sys.setrecursionlimit(10**7)
    examB()
"""
142
12 9 1445 0 1
asd dfg hj o o
aidn
"""