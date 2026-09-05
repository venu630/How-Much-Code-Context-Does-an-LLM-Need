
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
         
    
    for c in range(1, 99):
        def f(x):
             

        
        while g == 1:
            
            for i in range(r):
                
            
            while k < r and g == 1:
                
                for i in range(min(m, r - k)):
                    
                    
                
                
            
        if g == n:
            
            while g == 1:
                
                
        if g < n:
            if is_prime_miller_rabin(g):
                 
            elif is_prime_miller_rabin(n // g):
                 
     

def prime_factorize_dict(n):
    
    
    while i * i <= n:
        while n % i == 0:
            
            
        
        if i != 101 or n < 1<<20:
            
        while n > 1:
            if is_prime_miller_rabin(n):
                
                
            
            while n % j == 0:
                
                
    if n > 1:
        
     


input()
for value in prime_factorize_dict(n - 1).values():
    


def get_divisors(n):
     
     
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            lower_divisors.append(i)
            if n // i != i:
                upper_divisors.append()
     

for divisor in get_divisors(n)[1:]:
    
    while tmp % divisor == 0:
        
    if tmp % divisor == 1:
        

print(ans)