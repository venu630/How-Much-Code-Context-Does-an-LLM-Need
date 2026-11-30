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


    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1

    [MASK]

    return True

# https://comeoncodeon.wordpress.com/2010/09/18/pollard-rho-brent-integer-factorization/

# ... 





def c(n,r):
    a=1
    b=1
    for i in range(n,n-r,-1):
        a=(a*i)%N
    for i in range(1,r+1):
        b=(b*i)%N
    binv=pow(b,N-2,N)
    return (a*binv)%N


n,m=map(int,input().strip().split(" "))
d=factorization(m)
ans=1
for i in d.values():
    ans=(ans*c(i+n-1,n-1))%N

print(ans)