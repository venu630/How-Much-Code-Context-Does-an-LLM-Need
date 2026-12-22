input()
input()   
    FACT.append(FACT[-1]*i%mod)
    FACT_INV.append(FACT_INV[-1]*i%mod)
FACT_INV.reverse()
    if 0<=b<=a:
         
    else:
         
    if H==W==0:
         
    DP=[[[0,0]for j in range(W+1)]for i in range(H+1)]
    DP[0][0][0]=1
    DP[0][0][1]=1
                DP[nexth][w][0]+=DP[h][w][1]*FACT_INV[nexth-h]
                DP[nexth][w][0]%=mod
                DP[h][nextw][1]+=DP[h][w][0]*FACT_INV[nextw-w]
                DP[h][nextw][1]%=mod
     
    RET=0
            RET+=rect(bh,w-bw)*rect(h-bh,bw)*Combi(h,bh)*Combi(w,bw)
            RET%=mod
     
    HR=[0]*H
        if i & (1<<h)!=0:
            HR[h]=1
        WR=[0]*W
            if j & (1<<w)!=0:
                WR[w]=1
        okflag=1
        [MASK]
        if okflag==0:
            
        okflag=1
            if WR[w]==1:
                
            coinc=0
            dif=0
                if HR[h]==1:
                    
                if coinc==0:
                    coinc=A[h][w]
                elif A[h][w]!=coinc:
                    dif=1
                    
            if dif==0:
                okflag=0
                
        if okflag==0:
            
        H0=HR.count(1)
        W0=WR.count(1)
        if H0==H and W0==W:
            ANS+=rect(H,W)
        else:
            ANS+=calc(H0,W0)
        ANS%=mod
print(ANS)