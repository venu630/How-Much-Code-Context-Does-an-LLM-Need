     
            divisors.append(i)
                divisors.append()
     
        
    
        
        
     
    
    
        
     
        
    aa.sort(key=lambda x:x[0])
        
    aa.sort(key=lambda x:x[1])
       
     
        
    
        
        
     
            
               
     
     
        
          
        
            
            
         
            
            
    a.sort()
    
    
            
            
            
            
    a.sort(key=lambda x:x[1])
     
             
          
             
            
             
        
        
            
            
                
         
'''
def cmb(n, r, p):
    if (r < 0) or (n < r):
        return 0
    r = min(r, n - r)
    return fact[n] * factinv[r] * factinv[n-r] % p
p = 2
N = 10 ** 6 + 2
fact = [1, 1]  # fact[n] = (n! mod p)
factinv = [1, 1]  # factinv[n] = ((n!)^(-1) mod p)
inv = [0, 1]  # factinv 計算用
for i in range(2, N + 1):
    fact.append((fact[-1] * i) % p)
    inv.append((-inv[p % i] * (p // i)) % p)
    factinv.append((factinv[-1] * inv[-1]) % p)
'''
     


        
        
    
    
[MASK]
    seg[xy].append(chain)
    
    exit()
    
                
                
    
    exit()
    
    exit()
    
                
                
    
    exit()
