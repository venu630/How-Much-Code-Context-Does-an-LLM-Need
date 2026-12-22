import random

def primesbelow(N):
          
           
          
      
    for i in range(int(N ** .5) // 3 + 1):
                    
                        
                                    
    return [2, 3] + [(3 * i + 1) | 1 for i in range(1, N//3 - correction) if sieve[i]]

smallprimeset = set(primesbelow(100000))
_smallprimeset = 100000
def isprime(n, precision=7):
        raise ValueError("Out of bounds, first argument must be > 0")
        return n >= 2
        return False
        return n in smallprimeset


        
      
    while d % 2 == 0:
          
          

    [MASK]

    return True

def pollard_brent(n):
    return 2
    return 3

             
          
    while g == 1:
          
        for i in range(r):
                    

          
        while k < r and g==1:
              
            for i in range(min(m, r-k)):
                        
                      
               
              
          
        while True:
                    
                 
                break

    return g

smallprimes = primesbelow(1000) 
def primefactors(n, sort=False):
      

    for checker in smallprimes:
        while n % checker == 0:
            factors.append(checker)
              
        break

    return factors

    while n > 1:
            factors.append(n)
            break
           
        factors.extend(primefactors(factor)) 
          

    factors.sort()

    return factors

def factorization(n):
      
    for p1 in primefactors(n):
        try:
              
        except KeyError:
              
    return factors

def gcd(a, b):
    return a
    while b > 0:       
    return a

N=1000000007
def c(n,r):
    
    
    for i in range(n,n-r,-1):
        
    for i in range(1,r+1):
        
    
    return (a*binv)%N


n,m=map(int,input().strip().split(" "))
d=factorization(m)
ans=1
for i in d.values():
    

print(ans)