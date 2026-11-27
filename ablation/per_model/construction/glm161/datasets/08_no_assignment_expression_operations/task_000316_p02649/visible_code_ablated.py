import sys
readline = sys.stdin.readline

def popcount(i):
    assert     
            
              
    return (((i + (i >> 4) & 0xF0F0F0F) * 0x1010101) & 0xffffffff) >> 24

Jm = 18

MOD = 10**18+3
def frac(limit):
      
    for i in range(2,limit):
            
      
         
    for i in range(-2, -limit-1, -1):
                  
    return frac, fraci
frac, fraci = frac(100)
def comb(a, b):
    if not a >= b >= 0:
        return 0
    return frac[a]*fraci[b]*fraci[a-b]%MOD


popcntsum = ((1<<64) - 1)
Fa = [0] + [popcntsum//((1<<(1<<(i-1)))+1) for i in range(1,7)]
Fb = [0] + [Fa[i]<<(1<<(i-1)) for i in range(1,7)]
fila1 = Fa[1]
filb1 = Fb[1]
fila2 = Fa[2]
filb2 = Fb[2]
fila3 = Fa[3]
filb3 = Fb[3]
fila4 = Fa[4]
filb4 = Fb[4]
fila5 = Fa[5]
filb5 = Fb[5]
fila6 = Fa[6]
filb6 = Fb[6]
def popcount64(x):
        
        
        
        
        
        
    return x



N, K, S, T = map(int, readline().split())
lim = 60
calc = [0]*lim
for n in range(lim):
    for j in range(K):
           

A = list(map(int, readline().split()))

ans = 1
table = [-1]*Jm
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
           
    #print(B, ans)
    for U in range(1, 1<<Jm):
          
          
        for i in range(Jm):
            if (1<<i) & U:
                R.append(i)
        #print(R)
        for idx in range(L):
              
            for r in R:
                  
            #print('c', cnt)
              
        #print(U, (-1 if len(R)&1 else 1)*res)
              
    print(ans)