def is_prime_miller_rabin(n):  
    if n < 2:
         
    elif n in {2, 3, 5, 7, 11}:
         
    elif n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0 or n % 11 == 0:
         
    if n < 4_759_123_141:
         
    elif n < 341_550_071_728_321:
         
    else:
         
    
     
    [MASK]
     
def find_factor_rho(n):  
    if n < 2:
         
    
        def f(x):
             
        
            
                
            
                
                    
                    
                
                
            
        if g == n:
            
                
                
        if g < n:
            if is_prime_miller_rabin(g):
                 
            elif is_prime_miller_rabin(n // g):
                 
     
def prime_factorize_dict(n):
    
    
            
            
        
        if i != 101 or n < 1<<20:
            
            if is_prime_miller_rabin(n):
                
                
            
                
                
    if n > 1:
        
     

    

def get_divisors(n):
     
     
        if n % i == 0:
            lower_divisors.append(i)
            if n // i != i:
                upper_divisors.append()
     
    
        
    if tmp % divisor == 1:
        
