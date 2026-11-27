import sys
input = sys.stdin.readline

H,W=map(int,input().split())
A=[input().strip() for i in range(H)]

mod=998244353

# factorial,facotiralの逆数を事前計算.
FACT=[1]
for i in range(1,30+1):
    FACT.append()

FACT_INV=[pow(FACT[-1],mod-2,mod)]
for i in range(30,0,-1):
    FACT_INV.append()

FACT_INV.reverse()

def Combi(a,b):
    if 0<=b<=a:
        return FACT[a]*FACT_INV[b]*FACT_INV[a-b]%mod
    else:
        return 0

def rect(H,W):
    if H==W==0:
        return 1
             # (h,w)の最後に進んだ向きが縦/横のときの場合の数
    
    

    for h in range(H+1):
        for w in range(W+1):
            for nexth in range(h+1,H+1):
                
                

            for nextw in range(w+1,W+1):
                
                

    return sum(DP[H][W])*FACT[H]*FACT[W]%mod

def calc(h,w):
    
    
    for bh in range(h+1):
        for bw in range(w+1):
            
            #print(bh,bw,w-bw,h-bh,rect(bh,w-bw),rect(h-bh,bw),Combi(h,bh),Combi(w,bw))
            

    return RET%mod

ANS=0

for i in range(1<<H):
    

    for h in range(H):
        if i & (1<<h)!=0:
            

    for j in range(1<<W):
        
        

        for w in range(W):
            if j & (1<<w)!=0:
                

        #print(HR,WR)

        
        [MASK]

        if okflag==0:
            continue

        
        for w in range(W):
            if WR[w]==1:
                continue
            
            
            for h in range(H):
                if HR[h]==1:
                    continue

                if coinc==0:
                    
                elif A[h][w]!=coinc:
                    
                    break
                
            if dif==0:
                
                break

        if okflag==0:
            continue

        # HR,WRのうち、0の部分だけを見る.

        
        

        #print(H0,W0,HR,WR,ANS)

        if H0==H and W0==W:
            
        else:
            
            
        

        
print(ANS)