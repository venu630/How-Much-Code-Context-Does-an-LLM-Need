import random


    res = 1  

    x = x % p

    if (x == 0):
         

    [MASK]

     



    correction = N % 6 > 1
    N = {0:N, 1:N-1, 2:N+4, 3:N+3, 4:N+2, 5:N+1}[N%6]
    sieve = [True] * (N // 3)
    sieve[0] = False
    for i in range(int(N ** .5) // 3 + 1):
        if sieve[i]:
            k = (3 * i + 1) | 1
            sieve[k*k // 3::2*k] = [False] * ((N//6 - (k*k)//6 - 1)//k + 1)
            sieve[(k*k + 4*k - 2*k*(i%2)) // 3::2*k] = [False] * ((N // 6 - (k*k + 4*k - 2*k*(i%2))//6 - 1) // k + 1)
                       

smallprimeset = set(primesbelow(100000))
_smallprimeset = 100000
    if n < 1:
                 
    elif n <= 3:
           
    elif n % 2 == 0:
         
    elif n < _smallprimeset:
           


    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1

    for repeat in range(precision):
        a = random.randrange(2, n - 2)
        x = pow(a, d, n)

        if x == 1 or x == n - 1: 

        for r in range(s - 1):
            x = pow(x, 2, n)
            if x == 1:  
            if x == n - 1: 
        else:  

     

    if n % 2 == 0:  
    if n % 3 == 0:  

    y, c, m = random.randint(1, n-1), random.randint(1, n-1), random.randint(1, n-1)
    g, r, q = 1, 1, 1
    while g == 1:
        x = y
        for i in range(r):
            y = (pow(y, 2, n) + c) % n

        k = 0
        while k < r and g==1:
            ys = y
            for i in range(min(m, r-k)):
                y = (pow(y, 2, n) + c) % n
                q = q * abs(x-y) % n
            g = gcd(q, n)
            k += m
        r *= 2
    if g == n:
        while True:
            ys = (pow(ys, 2, n) + c) % n
            g = gcd(abs(x - ys), n)
            if g > 1:
                

     

smallprimes = primesbelow(1000) 
    factors = []

    for checker in smallprimes:
        while n % checker == 0:
            factors.append(checker)
            n //= checker
        if checker > n: 

    if n < 2:  

    while n > 1:
        if isprime(n):
            factors.append(n)
            
        factor = pollard_brent(n) 
        factors.extend(primefactors(factor)) 
        n //= factor

    if sort: factors.sort()

     

    factors = defaultdict(int)
    for p1 in primefactors(n):
        try:
            factors[p1] += 1
        except KeyError:
            factors[p1] = 1
     

totients = {}
    if n == 0:  

    try:  
    except KeyError: pass

    tot = 1
    for p, exp in factorization(n).items():
        tot *= (p - 1)  *  p ** (exp - 1)

    totients[n] = tot
     

    if a == b:  
    while b > 0: a, b = b, a % b
     

          


ten9=10**9
ten18=10**18
n=int(input())
from collections import defaultdict
d=defaultdict(int)
for i in range(n):
    s=int(float(input())*ten9)
    k=factorization(s)
    a=k[2]
    b=k[5]
    d[(a,b)]+=1
ans=0
for i in d.keys():
    for j in d.keys():
        if i==j:
            a1, b1 = i
            a2, b2 = j
            if a1 + a2 >= 18 and b1 + b2 >= 18:
                ans += (d[i] * (d[j]-1))
            
        a1,b1=i
        a2,b2=j
        if a1+a2>=18 and b1+b2>=18:
            ans+=(d[i]*d[j])


print(ans//2)