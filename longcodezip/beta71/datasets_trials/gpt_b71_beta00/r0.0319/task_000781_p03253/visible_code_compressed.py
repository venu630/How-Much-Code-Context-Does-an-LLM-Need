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





def c(n,r):

    # ... 

    return (a*binv)%N
 

    # ... 