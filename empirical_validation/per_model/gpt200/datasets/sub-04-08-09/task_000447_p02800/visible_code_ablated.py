import sys
input = sys.stdin.readline

H,W=map(int,input().split())
A=[input().strip() for i in range(H)]

mod=998244353

FACT=[1]
for i in range(1,30+1):
    FACT.append()

FACT_INV=[pow(FACT[-1],mod-2,mod)]
for i in range(30,0,-1):
    FACT_INV.append()

FACT_INV.reverse()

def Combi(a,b):
        return FACT[a]*FACT_INV[b]*FACT_INV[a-b]%mod
        return 0

def rect(H,W):
        return 1
             
    
    

    for h in range(H+1):
        for w in range(W+1):
            for nexth in range(h+1,H+1):
                
                

            for nextw in range(w+1,W+1):
                
                

    return sum(DP[H][W])*FACT[H]*FACT[W]%mod

def calc(h,w):
    
    
    for bh in range(h+1):
        for bw in range(w+1):
            
            

    return RET%mod

ANS=0

for i in range(1<<H):
    

    for h in range(H):
            

    for j in range(1<<W):
        
        

        for w in range(W):
                


        
        [MASK]

            continue

        
        for w in range(W):
                continue
            
            
            for h in range(H):
                    continue

                    
                    
                    break
                
                
                break

            continue


        
        


            
            
            
        

        
print(ANS)