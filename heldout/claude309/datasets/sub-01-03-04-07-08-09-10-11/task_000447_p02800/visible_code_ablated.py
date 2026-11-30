input = sys.stdin.readline
H,W=map(int,input().split())
A=[input().strip()for i in range(H)]
mod=998244353
FACT=[1]
for i in range(1,30+1):
    FACT.append()
FACT_INV=[pow(FACT[-1],mod-2,mod)]
for i in range(30,0,-1):
    FACT_INV.append()
FACT_INV.reverse()
         
         
         
          
    
    
    for h in range(H+1):
        for w in range(W+1):
            for nexth in range(h+1,H+1):
                
                
            for nextw in range(w+1,W+1):
                
                
     
    
    for bh in range(h+1):
        for bw in range(w+1):
            
            
     
ANS=0
for i in range(1<<H):
    
    for h in range(H):
            
    for j in range(1<<W):
        
        for w in range(W):
                
        
        [MASK]
            
        
        for w in range(W):
                
            
            
            for h in range(H):
                    
                    
                    
                    
                
                
            
        
        
            
            
        
print(ANS)