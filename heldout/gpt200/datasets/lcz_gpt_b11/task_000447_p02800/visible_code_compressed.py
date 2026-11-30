import sys
input = sys.stdin.readline
 

H,W=map(int,input().split())
A=[input().strip() for i in range(H)]
 

# ... 

FACT_INV=[pow(FACT[-1],mod-2,mod)]
for i in range(30,0,-1):
    FACT_INV.append(FACT_INV[-1]*i%mod)
 

# ... 



 
def rect(H,W):

    # ... 

            for nextw in range(w+1,W+1):
                DP[h][nextw][1]+=DP[h][w][0]*FACT_INV[nextw-w]
                DP[h][nextw][1]%=mod
 

    return sum(DP[H][W])*FACT[H]*FACT[W]%mod


 
def calc(h,w):
    RET=0
    

    for bh in range(h+1):
        for bw in range(w+1):
            RET+=rect(bh,w-bw)*rect(h-bh,bw)*Combi(h,bh)*Combi(w,bw)
            #print(bh,bw,w-bw,h-bh,rect(bh,w-bw),rect(h-bh,bw),Combi(h,bh),Combi(w,bw))
            RET%=mod
 

    return RET%mod
 
ANS=0
 

for i in range(1<<H):
    HR=[0]*H
 

    for h in range(H):
        if i & (1<<h)!=0:
            HR[h]=1
 

    for j in range(1<<W):
        

        WR=[0]*W
 

        for w in range(W):
            if j & (1<<w)!=0:
                WR[w]=1
 

        #print(HR,WR)
 

        okflag=1
        [MASK]
 

        if okflag==0:
            continue
 

    # ... 

                if coinc==0:
                    coinc=A[h][w]
                elif A[h][w]!=coinc:
                    dif=1
                    break
                

            if dif==0:
                okflag=0
                break
 

        if okflag==0:
            continue
 

        # HR,WRのうち、0の部分だけを見る.
 

    # ... 

        #print(H0,W0,HR,WR,ANS)
 

        if H0==H and W0==W:
            ANS+=rect(H,W)
        else:
            ANS+=calc(H0,W0)
            

        ANS%=mod
 
        

    # ... 