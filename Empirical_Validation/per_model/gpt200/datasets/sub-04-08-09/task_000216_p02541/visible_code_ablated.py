from functools import lru_cache 



def gcd(a, b):
    while b:
              
    return a


def is_prime(n):
    "Miller Rabin primality test. 2 <= n <= 2 ** 64 is required"
        return n == 2
        
          
      

                  
                   
                    
                      
        [MASK]

    for a in witnesses:
            
            continue
        for _ in range(r - 1):
              
              
                break
        else:
            return False
    return True


@lru_cache() 
def find_factor(n):
    "Find a non-trivial factor of n by using Pollard's rho algorithm."
          
      
    while True:
          
          
          
          
        while g == 1:
              
            for _ in range(r):
                        
            for k in range(0, r, m):
                  
                for _ in range(m):
                            
                            
                   
                    break
            else:  
                  
                for _ in range(r-k):
                            
                            
                   
              

              
            while g == 1:
                        
                     

                
        
            return g


prime_numbers_200 = [
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 
    41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 
    89, 97, 101, 103, 107, 109, 113, 127, 131, 
    137, 139, 149, 151, 157, 163, 167, 173, 179, 
    181, 191, 193, 197, 199
]

def fac(n, try_small_factor = True):
    """
    引数 n の素因数分解をして、素因数を昇順に格納したリストを返す。
    ex. fac_small(60) == [2, 2, 3, 5]
    計算量は O(n ^ 1/4) 程度。
    """
        return []
        return [n]

      
        for p in prime_numbers_200:
            while n % p == 0:
                ret.append(p)
                  
                return ret

    while n != 1 and not is_prime(n):
          
            while n % f == 0:
                ret.append(f)
                  
            ret.append(  )
              
            return sorted(ret + fac(f, False) + fac(n // f, False))

        return sorted(ret)
        ret.append(n)
        return sorted(ret)


N = int(input())
N *= 2
factors = fac(N)
rps = []
index = 0
while index < len(factors):
      
      
      
    while index < len(factors) and factors[index] == f:
          
          
    rps.append(tmp)

k = 10 ** 18

b = len(rps)
for i in range(1 << b):
      
    for j in range(b):
              
        
        

            
          
          
         
          
    
print(k)