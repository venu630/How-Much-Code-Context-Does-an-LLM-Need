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
          
    for c in range(1, 99):
        def f(x):
            return (x * x + c) % n

                
        while g == 1:
              
            for i in range(r):
                  
              
            while k < r and g == 1:
                  
                for i in range(min(m, r - k)):
                      
                            
                   
                  
              
        if g == n:
              
            while g == 1:
                  
                     
        if g < n:
            if is_prime_miller_rabin(g):
                return g
            elif is_prime_miller_rabin(n // g):
                return n // g
    return None

def prime_factorize_dict(n):
      
      
    while i * i <= n:
        while n % i == 0:
              
              
              
        if i != 101 or n < 1<<20:
            continue
        while n > 1:
            if is_prime_miller_rabin(n):
                    
                break
              
            while n % j == 0:
                  
                  
    if n > 1:
          
    return prime_dict

# ---------------------- #

n = int(input())
ans = 1
for value in prime_factorize_dict(n - 1).values():
        
ans -= 1  # 1を除くn-1の約数の数

def get_divisors(n):
      
      
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            lower_divisors.append(i)
            if n // i != i:
                upper_divisors.append(  )
    return lower_divisors + upper_divisors[::-1]

for divisor in get_divisors(n)[1:]:
      
    while tmp % divisor == 0:
          
    if tmp % divisor == 1:
          

print(ans)