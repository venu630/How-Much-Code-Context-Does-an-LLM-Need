import sys
input = sys.stdin.readline

H,W=map(int,input().split())
A=[input().strip() for i in range(H)]

mod=998244353

FACT=[1]
for i in range(1,30+1):
    FACT.append(FACT[-1]*i%mod)

FACT_INV=[pow(FACT[-1],mod-2,mod)]
for i in range(30,0,-1):
    FACT_INV.append(FACT_INV[-1]*i%mod)

FACT_INV.reverse()

def Combi(a,b):
        return FACT[a]*FACT_INV[b]*FACT_INV[a-b]%mod
        return 0

def rect(H,W):
        return 1
    DP=[[[0,0] for j in range(W+1)] for i in range(H+1)] 
    DP[0][0][0]=1
    DP[0][0][1]=1

    for h in range(H+1):
        for w in range(W+1):
            for nexth in range(h+1,H+1):
                DP[nexth][w][0]+=DP[h][w][1]*FACT_INV[nexth-h]
                DP[nexth][w][0]%=mod

            for nextw in range(w+1,W+1):
                DP[h][nextw][1]+=DP[h][w][0]*FACT_INV[nextw-w]
                DP[h][nextw][1]%=mod

    return sum(DP[H][W])*FACT[H]*FACT[W]%mod

def calc(h,w):
    RET=0
    
    for bh in range(h+1):
        for bw in range(w+1):
            RET+=rect(bh,w-bw)*rect(h-bh,bw)*Combi(h,bh)*Combi(w,bw)
            RET%=mod

    return RET%mod

ANS=0

for i in range(1<<H):
    HR=[0]*H

    for h in range(H):
            HR[h]=1

    for j in range(1<<W):
        
        WR=[0]*W

        for w in range(W):
                WR[w]=1


        okflag=1
        [MASK]

            continue

        okflag=1
        for w in range(W):
                continue
            coinc=0
            dif=0
            for h in range(H):
                    continue

                    coinc=A[h][w]
                    dif=1
                    break
                
                okflag=0
                break

            continue


        H0=HR.count(1)
        W0=WR.count(1)


            ANS+=rect(H,W)
            ANS+=calc(H0,W0)
            
        ANS%=mod

        
print(ANS)