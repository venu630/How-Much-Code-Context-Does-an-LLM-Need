import sys

def popcount(i):
    assert     
            
              
    return (((i + (i >> 4) & 0xF0F0F0F) * 0x1010101) & 0xffffffff) >> 24


def frac(limit):
      
    for i in range(2,limit):
            
      
         
    for i in range(-2, -limit-1, -1):
                  
    return frac, fraci
def comb(a, b):
    if not a >= b >= 0:
        return 0
    return frac[a]*fraci[b]*fraci[a-b]%MOD


def popcount64(x):
        
        
        
        
        
        
    return x



      readline()
for n in range(lim):
    for j in range(K):
           

   readline()

[MASK]


if not ans:
    print(ans)
else:
      
      
    for idx in range(N):
        for i in range(Jm):
            if table[i] == 1:
                if not (A[idx] & (1<<i)):
                    break
            if table[i] == 0:
                if (A[idx] & (1<<i)):
                    break
        else:
              
              
              
            for i in range(Jm):
                if table[i] == -1:
                      
                      
                    if A[idx] & (1<<i):
                          
            B.append(res)
    
      
      
      

          
    for i in range(Jm):
        for idx in range(L):
              
            for jdx in range(idx+1, L):
                if (1<<i) & B[idx] == (1<<i) & B[jdx]:
                      
              
    
    
      
    for k in range(1, K+1):
           
    for U in range(1, 1<<Jm):
          
          
        for i in range(Jm):
            if (1<<i) & U:
                R.append(i)
        for idx in range(L):
              
            for r in R:
                  
              
              
    print(ans)