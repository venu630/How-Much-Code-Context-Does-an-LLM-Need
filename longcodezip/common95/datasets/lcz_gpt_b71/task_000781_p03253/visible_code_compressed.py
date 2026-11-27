# ... 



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
 

    # ... 

    [MASK]
 
    return True
 
# https://comeoncodeon.wordpress.com/2010/09/18/pollard-rho-brent-integer-factorization/

# ... 


def primefactors(n, sort=False):

    # ... 

    if n < 2: return factors
 

    # ... 

    return factors



def factorization(n):
    factors = {}
    for p1 in primefactors(n):
        try:
            factors[p1] += 1
        except KeyError:
            factors[p1] = 1
    return factors



def gcd(a, b):
    if a == b: return a
    while b > 0: a, b = b, a % b
    return a

N=1000000007


def c(n,r):

    # ... 

    return (a*binv)%N
 


n,m=map(int,input().strip().split(" "))
d=factorization(m)

ans=1
for i in d.values():
    ans=(ans*c(i+n-1,n-1))%N
 

print(ans)