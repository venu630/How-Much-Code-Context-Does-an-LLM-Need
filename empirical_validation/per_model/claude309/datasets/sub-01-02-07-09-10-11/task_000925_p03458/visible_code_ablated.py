input()
def ch(a):
    ax=a[1]
    ay=a[0]
    if 0<=ax and ax<=2*K-1:
        if 0<=ay and ay<=2*K-1:
             
     
def ch4(a,b,c,d):
    Li=[a,b,c,d]
    for i in range(4):
        if ch(Li[i]):
             
     
def app(a):
    aa=[0,0]
    for i in range(2):
        aa[i]=a[i]
        if aa[i]<0:
            aa[i]=0
        elif aa[i]>2*K-1:
            aa[i]=2*K-1
     
def paint(a,bw):
    S[a[0]][a[1]]+=bw
     
for _ in range(N):
    sx,sy,sc=input().split()
    x=int(sx)%(2*K)
    y=int(sy)%(2*K)
    if sc=="W":
        bw=1
    else:
        bw=-1
    s=(x-(K-1),y-(K-1))
    for i in range(len(dx)):
        ld=[s[0]+dx[i],s[1]+dy[i]]
        ru=[ld[0]+(K-1),ld[1]+(K-1)]
        lu=[ru[0],ld[1]]
        rd=[ld[0],ru[1]]
        [MASK]
    if bw==-1:
        S[0][0]+=1
        S[-1][-1]+=1
        S[0][-1]-=1
        S[-1][0]-=1
for i in range(2*K+1):
    for j in range(2*K):
        S[i][j+1]+=S[i][j]
for j in range(2*K+1):
    for i in range(2*K):
        S[i+1][j]+=S[i][j]
for i in range(2*K+1):
    for j in range(2*K+1):
        if S[i][j]>ans:
            ans=S[i][j]
print(ans)