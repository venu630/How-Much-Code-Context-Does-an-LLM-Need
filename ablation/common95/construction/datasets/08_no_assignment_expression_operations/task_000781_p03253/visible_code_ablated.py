#a module for any prime implication
import random

def primesbelow(N):
    # http://stackoverflow.com/questions/2068372/fastest-way-to-list-all-primes-below-n-in-python/3035188#3035188
    #""" Input N>=6, Returns a list of primes, 2 <= p < N """
          
           
          
      
    for i in range(int(N ** .5) // 3 + 1):
        if sieve[i]:
                    
                        
                                    
    return [2, 3] + [(3 * i + 1) | 1 for i in range(1, N//3 - correction) if sieve[i]]

smallprimeset = set(primesbelow(100000))
_smallprimeset = 100000
def isprime(n, precision=7):
    # http://en.wikipedia.org/wiki/Miller-Rabin_primality_test#Algorithm_and_running_time
    if n < 1:
        raise ValueError("Out of bounds, first argument must be > 0")
    elif n <= 3:
        return n >= 2
    elif n % 2 == 0:
        return False
    elif n < _smallprimeset:
        return n in smallprimeset


        
      
    while d % 2 == 0:
          
          

    [MASK]

    return True

# https://comeoncodeon.wordpress.com/2010/09/18/pollard-rho-brent-integer-factorization/
def pollard_brent(n):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3

             
          
    while g == 1:
          
        for i in range(r):
                    

          
        while k < r and g==1:
              
            for i in range(min(m, r-k)):
                        
                      
               
              
          
    if g == n:
        while True:
                    
                 
            if g > 1:
                break

    return g

smallprimes = primesbelow(1000) # might seem low, but 1000*1000 = 1000000, so this will fully factor every composite < 1000000
def primefactors(n, sort=False):
      

    for checker in smallprimes:
        while n % checker == 0:
            factors.append(checker)
              
        if checker > n: break

    if n < 2: return factors

    while n > 1:
        if isprime(n):
            factors.append(n)
            break
           # trial division did not fully factor, switch to pollard-brent
        factors.extend(primefactors(factor)) # recurse to factor the not necessarily prime factor returned by pollard-brent
          

    if sort: factors.sort()

    return factors

def factorization(n):
      
    for p1 in primefactors(n):
        try:
              
        except KeyError:
              
    return factors

def gcd(a, b):
    if a == b: return a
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