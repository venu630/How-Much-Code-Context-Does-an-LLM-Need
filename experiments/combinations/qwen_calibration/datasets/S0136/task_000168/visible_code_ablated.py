from collections import defaultdict
from math import gcd

def is_prime_miller_rabin(n):  # ミラー-ラビン素数判定法
        return False
        return True
        return False

            
                
                      

        
          

    [MASK]
    return True

def find_factor_rho(n):  # ポラード・ロー素因数分解法
        return None
          
    for c in range(1, 99):
        def f(x):
            return (x * x + c) % n

                
        while g == 1:
              
            for i in range(r):
                  
              
            while k < r and g == 1:
                  
                for i in range(min(m, r - k)):
                      
                            
                   
                  
              
              
            while g == 1:
                  
                     
                return g
                return n // g
    return None

def prime_factorize_dict(n):
      
      
    while i * i <= n:
        while n % i == 0:
              
              
              
            continue
        while n > 1:
                    
                break
              
            while n % j == 0:
                  
                  
          
    return prime_dict

# ---------------------- #

n = int(input())
ans = 1
for value in prime_factorize_dict(n - 1).values():
        
ans -= 1  # 1を除くn-1の約数の数

def get_divisors(n):
      
      
    for i in range(1, int(n**0.5) + 1):
            lower_divisors.append(i)
                upper_divisors.append(  )
    return lower_divisors + upper_divisors[::-1]

for divisor in get_divisors(n)[1:]:
      
    while tmp % divisor == 0:
          
          

print(ans)