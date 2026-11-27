def cmb(n, r, mod):#コンビネーションの高速計算　
    if ( r<0 or r>n ):
        return 0
    r = min(r, n-r)
    return g1[n] * g2[r] * g2[n-r] % mod

mod = 998244353
N = 2*10**3
g1 = [1]*(N+1) # 元テーブル
g2 = [1]*(N+1) #逆元テーブル
inverse = [1]*(N+1) #逆元テーブル計算用テーブル

for i in range( 2, N + 1 ):
    g1[i]=( ( g1[i-1] * i ) % mod )
    inverse[i]=( ( -inverse[mod % i] * (mod//i) ) % mod )
    g2[i]=( (g2[i-1] * inverse[i]) % mod )
inverse[0]=0

import time
S=input()
N=len(S)
#print(N)
start=time.time()
if N==1:
    exit(print(1))

dp=[[[-10**5 for i in range(N+2)] for j in range(N+2)] for k in range(N+1)]
dpf=[[[-10**5 for i in range(N+2)] for j in range(N+2)] for k in range(N+1)]

dpf[0][0][0]=1
if S[0]=="0":
    dpf[1][1][0]=0
if S[1]=="0":
    dp[1][1][0]=0
if S[0]=="1":
    dpf[1][0][1]=0
if S[1]=="1":
    dp[1][0][1]=0
dpf[1][0][0]=2
Zero=1-int(S[0])+1-int(S[1])
One=int(S[0])+int(S[1])
for i in range(1,N-1):
    c0=1-int(S[i+1])
    c1=int(S[i+1])
    for j in range(Zero+1):
        for k in range(One+1):
            if dpf[i][j][k]>=0:
                # take next char, add to buffer, then process
                nj,nk=j+c0,k+c1
                # can remove a 0 from front (discard 0, keep something) or discard 1
                if nj>0:
                    dpf[i+1][nj-1][nk]=max(dpf[i+1][nj-1][nk],dpf[i][j][k])
                if nk>0:
                    dpf[i+1][nj][nk-1]=max(dpf[i+1][nj][nk-1],dpf[i][j][k])
                dp[i+1][nj][nk]=max(dp[i+1][nj][nk],dpf[i][j][k])
            if dp[i][j][k]>=0:
                nj,nk=j+c0,k+c1
                if nj>0:
                    dpf[i+1][nj-1][nk]=max(dpf[i+1][nj-1][nk],dp[i][j][k])
                if nk>0:
                    dpf[i+1][nj][nk-1]=max(dpf[i+1][nj][nk-1],dp[i][j][k])
                dp[i+1][nj][nk]=max(dp[i+1][nj][nk],dp[i][j][k])
    Zero+=1-int(S[i+1])
    One+=int(S[i+1])

data=[[[(dp[i][j][k]>=0 or dpf[i][j][k]>=0)&((j,k)!=(0,0)) for k in range(N+1)] for j in range(N+1)] for i in range(N)]
med=time.time()
#print(med-start)

S=[S[-i-1] for i in range(N)]
Zero=0
One=0
ans=1
check=set([])
one,zero=S.count("1"),S.count("0")
for i in range(N):
    Zero+=(S[i]=="1")
    One+=(S[i]=="0")
    for j in range(zero+1):
        for k in range(one+1):
            if data[N-1-i][j][k]:
                check.add((j,k))
    ncheck=set([])
    for j,k in check:
        A,B=1,1
        if j!=0:
            A=cmb(Zero+j-1,j,mod)
        if k!=0:
            B=cmb(One+k-1,k,mod)
        ans+=A*B
        ans%=mod
        a,b=1-int(S[i]),int(S[i])
        if j>=a and k>=b:
            ncheck.add((j-a,k-b))
    check=ncheck
    zero-=1-int(S[i])
    one-=int(S[i])

print(ans)

def check():
    res=0
    for i in range(N):
        for j in range(N+1):
            for k in range(N+1) :
                if data[i][j][k]:
                    print(i,j,k)
                    res+=1
    return res
#print(time.time()-start)
