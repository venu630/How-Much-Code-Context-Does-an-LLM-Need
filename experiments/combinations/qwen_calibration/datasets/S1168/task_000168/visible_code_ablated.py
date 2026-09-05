from collections import defaultdict
from math import gcd

def is_prime_miller_rabin(n):  # ミラー-ラビン素数判定法
    if n < 2:
        return False
    elif n in {2, 3, 5, 7, 11}:
        return True
    elif n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0 or n % 11 == 0:
        return False

    if n < 4_759_123_141:
         
    elif n < 341_550_071_728_321:
         
    else:
         

    
     

    [MASK]
    return True

def find_factor_rho(n):  # ポラード・ロー素因数分解法
    if n < 2:
        return None
    
        def f(x):
            return (x*x+c)%n

        
            
                
            
                
                    
                    
                
                
            
        if g == n:
            
                
                
        if g < n:
            if is_prime_miller_rabin(g):
                return g
            elif is_prime_miller_rabin(n // g):
                return n//g
    return None

def prime_factorize_dict(n):
    
    
            
            
        
        if i != 101 or n < 1<<20:
            continue
            if is_prime_miller_rabin(n):
                
                break
            
                
                
    if n > 1:
        
    return prime_dict

# ---------------------- #

n=int(input())
ans = 1
    
ans -= 1  # 1を除くn-1の約数の数

def get_divisors(n):
     
     
        if n % i == 0:
            lower_divisors.append(i)
            if n // i != i:
                upper_divisors.append()
    return lower_divisors+upper_divisors[::-1]

    
        
    if tmp % divisor == 1:
        

print(ans)