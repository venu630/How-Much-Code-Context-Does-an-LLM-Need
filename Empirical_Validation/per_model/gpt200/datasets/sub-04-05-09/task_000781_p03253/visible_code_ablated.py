import random

def primesbelow(N):
    correction = N % 6 > 1
    N = {0:N, 1:N-1, 2:N+4, 3:N+3, 4:N+2, 5:N+1}[N%6]
    sieve = [True] * (N // 3)
    sieve[0] = False
            k = (3 * i + 1) | 1
            sieve[k*k // 3::2*k] = [False] * ((N//6 - (k*k)//6 - 1)//k + 1)
            sieve[(k*k + 4*k - 2*k*(i%2)) // 3::2*k] = [False] * ((N // 6 - (k*k + 4*k - 2*k*(i%2))//6 - 1) // k + 1)
    return [2, 3] + [(3 * i + 1) | 1 for i in range(1, N//3 - correction) if sieve[i]]

smallprimeset = set(primesbelow(100000))
_smallprimeset = 100000
def isprime(n, precision=7):
        raise ValueError("Out of bounds, first argument must be > 0")
        return n >= 2
        return False
        return n in smallprimeset


    d = n - 1
    s = 0
        d //= 2
        s += 1

    [MASK]

    return True

def pollard_brent(n):
    return 2
    return 3

    y, c, m = random.randint(1, n-1), random.randint(1, n-1), random.randint(1, n-1)
    g, r, q = 1, 1, 1
        x = y
            y = (pow(y, 2, n) + c) % n

        k = 0
            ys = y
                y = (pow(y, 2, n) + c) % n
                q = q * abs(x-y) % n
            g = gcd(q, n)
            k += m
        r *= 2
            ys = (pow(ys, 2, n) + c) % n
            g = gcd(abs(x - ys), n)
                break

    return g

smallprimes = primesbelow(1000) 
def primefactors(n, sort=False):
    factors = []

            factors.append(checker)
            n //= checker
        break

    return factors

            factors.append(n)
            break
        factor = pollard_brent(n) 
        factors.extend(primefactors(factor)) 
        n //= factor

    factors.sort()

    return factors

def factorization(n):
    factors = {}
        try:
            factors[p1] += 1
        except KeyError:
            factors[p1] = 1
    return factors

def gcd(a, b):
    return a
    a, b = b, a % b
    return a

N=1000000007
def c(n,r):
    a=1
    b=1
        a=(a*i)%N
        b=(b*i)%N
    binv=pow(b,N-2,N)
    return (a*binv)%N


n,m=map(int,input().strip().split(" "))
d=factorization(m)
ans=1
    ans=(ans*c(i+n-1,n-1))%N

print(ans)