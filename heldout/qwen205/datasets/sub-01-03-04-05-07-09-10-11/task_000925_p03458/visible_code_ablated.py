input = sys.stdin.readline
N,K=map(int,input().split())
S=[[0]*(2*K+1) for _ in range(2*K+1)]
dx=[0,0,K,2*K,K,0,-K,-2*K,-K,2*K,2*K,-2*K,-2*K]
dy=[0,2*K,K,0,-K,-2*K,-K,0,K,2*K,-2*K,2*K,-2*K]
    ax=a[1]
    ay=a[0]
             
     
    Li=[a,b,c,d]
             
     
    aa=[0,0]
        aa[i]=a[i]
            aa[i]=0
            aa[i]=2*K-1
     
    S[a[0]][a[1]]+=bw
     
    sx,sy,sc=input().split()
    x=int(sx)%(2*K)
    y=int(sy)%(2*K)
        bw=1
        bw=-1
    s=(x-(K-1),y-(K-1))
        ld=[s[0]+dx[i],s[1]+dy[i]]
        ru=[ld[0]+(K-1),ld[1]+(K-1)]
        lu=[ru[0],ld[1]]
        rd=[ld[0],ru[1]]
        [MASK]
    
        S[0][0]+=1
        S[-1][-1]+=1
        S[0][-1]-=1
        S[-1][0]-=1
        S[i][j+1]+=S[i][j]
        S[i+1][j]+=S[i][j]
ans=0
            ans=S[i][j]
print(ans)