    
     
      
    
    for i in range(int(N ** .5) // 3 + 1):
        if sieve[i]:
             
               
               
          
smallprimeset = set(primesbelow(100000))
_smallprimeset = 100000
    if n < 1:
                 
    elif n <= 3:
         
    elif n % 2 == 0:
         
    elif n < _smallprimeset:
           
    
    
    while d % 2 == 0:
        
        
    [MASK]
     
    if n % 2 == 0:  
    if n % 3 == 0:  
    
    
    while g == 1:
        
        for i in range(r):
             
        
        while k < r and g==1:
            
            for i in range(min(m, r-k)):
                 
                
            
            
        
    if g == n:
        while True:
             
            
            if g > 1:
                
     
smallprimes = primesbelow(1000) 
     
    for checker in smallprimes:
        while n % checker == 0:
            factors.append(checker)
            
        if checker > n: 
    if n < 2:  
    while n > 1:
        if isprime(n):
            factors.append(n)
            
        
        factors.extend(primefactors(factor))
        
    if sort: factors.sort()
     
     
    for p1 in primefactors(n):
        try:
            
        except KeyError:
            
     
    if a == b:  
    while b > 0: 
     
N=1000000007
    
    
    for i in range(n,n-r,-1):
        
    for i in range(1,r+1):
        
    
     
n,m=map(int,input().strip().split(" "))
d=factorization(m)
ans=1
for i in d.values():
    
print(ans)