    res=1
    x=x%p
    if (x == 0):
         
    [MASK]
     
    correction=N%6>1
    N= {0:N,1:N-1,2:N+4,3:N+3,4:N+2,5:N+1}[N%6]
    sieve= [True]* (N//3)
    sieve[0]=False
        if sieve[i]:
            k= (3*i+1)|1
            sieve[k*k//3::2*k]= [False]* ((N//6- (k*k)//6-1)//k+1)
            sieve[(k*k+4*k-2*k*(i%2))//3::2*k]= [False]* ((N//6- (k*k+4*k-2*k*(i%2))//6-1)//k+1)
          
    if n < 1:
                 
    elif n <= 3:
         
    elif n % 2 == 0:
         
    elif n < _smallprimeset:
           
    d=n-1
    s=0
        d//=2
        s+=1
        a=random.randrange(2,n-2)
        x=pow(a,d,n)
        if x == 1 or x == n - 1: 
            x=pow(x,2,n)
            if x == 1:  
            if x == n - 1: 
         
     
    if n % 2 == 0:  
    if n % 3 == 0:  
    y,c,m=random.randint(1,n-1),random.randint(1,n-1),random.randint(1,n-1)
    g,r,q=1,1,1
        x=y
            y= (pow(y,2,n)+c)%n
        k=0
            ys=y
                y= (pow(y,2,n)+c)%n
                q=q*abs(x-y)%n
            g=gcd(q,n)
            k+=m
        r*=2
    if g == n:
            ys= (pow(ys,2,n)+c)%n
            g=gcd(abs(x-ys),n)
            if g > 1:
                
     

    factors= []
            factors.append(checker)
            n//=checker
        if checker > n: 
    if n < 2:  
        if isprime(n):
            factors.append(n)
            
        factor=pollard_brent(n)
        factors.extend(primefactors(factor))
        n//=factor
    if sort: factors.sort()
     
    factors=defaultdict(int)
        try:
            factors[p1]+=1
        except KeyError:
            factors[p1]=1
     
    if n == 0:  
    try: 
    except KeyError:pass
    tot=1
        tot*= (p-1)*p** (exp-1)
    totients[n]=tot
     
    if a == b:  
    a,b=b,a%b
     
     
input()
    s=int(float(input())*ten9)
    k=factorization(s)
    a=k[2]
    b=k[5]
    d[(a,b)]+=1
        if i==j:
            a1,b1=i
            a2,b2=j
            if a1 + a2 >= 18 and b1 + b2 >= 18:
                ans+= (d[i]* (d[j]-1))
            
        a1,b1=i
        a2,b2=j
        if a1+a2>=18 and b1+b2>=18:
            ans+=(d[i]*d[j])
print(ans//2)