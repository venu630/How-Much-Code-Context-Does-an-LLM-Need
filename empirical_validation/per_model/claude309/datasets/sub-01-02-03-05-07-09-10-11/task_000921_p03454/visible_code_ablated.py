    seed_primes= [2,3,5,7,11,13,17,19,23,29,31,37,41,47,53,59,61,67,71,73,79,83,89,97]
        is_prime_common=self.is_prime_common(n)
        if is_prime_common is not None:
             
        if n < 2000000:
             
        else:
             
        if n == 1:  
        if n in Prime.seed_primes:  
        if any(map(lambda x: n % x == 0, self.seed_primes)):  
            if n % k == 0:
                 
         
        d=n-1
            d//=2
        witnesses=self.get_witnesses(n)
        [MASK]
         
            if num < 2047:
                 
            if num < 1373653:
                 
            if num < 25326001:
                 
            if num < 3215031751:
                 
            if num < 2152302898747:
                 
            if num < 3474749660383:
                 
            if num < 341550071728321:
                 
            if num < 38255123056546413051:
                 
             
         
        if a < b:
            a,b=b,a
        if b == 0:
             
            a,b=b,a%b
         
    @staticmethod
        p=Prime.seed_primes[seed%len(Prime.seed_primes)]
         
        if self.is_prime(n):
             
        x,y,d=2,2,1
        count=0
            count+=1
            x=self.f(x,n,seed)
            y=self.f(self.f(y,n,seed),n,seed)
            d=self.gcd(abs(x-y),n)
        if d == n:
             
         
        primes= {}
        if self.is_prime(n):
            primes[n]=1
             
            factor=self.find_factor(n)
            primes.setdefault(factor,0)
            primes[factor]+=1
            n//=factor
         
    if a < b:
        a,b=b,a
        a,b=b,a%b
     
    y=1
        if x % 2 == 1:
            y*=a
            y%=m
        x//=2
        a=a**2
        a%=M
     
    if s == 1:
         
    ans=0
    n=1
    c=9
        n+=1
        c*=10
    ans+=s//n
        c_r=9*10** (log_r-1)
        sum_r=log_r*c_r
            mid_f=0
                mid_f+=i*9*10** (i-1)
            if s <= mid_f:
                
            res=s-mid_f
            c_l=9*10** (log_l-1)
            if log_l * c_l + sum_r < res:
                
            g=gcd(log_r,log_l)
            if res % g != 0:
                
            c_l_max=min(c_l, (res-1)//log_l)
                if (res - log_l * c_l_max) % log_r == 0: 
                c_l_max-=1
            if c_l_max == 0:
                
            c_l_min=1
            if sum_r < res:
                c_l_min= (res-sum_r+log_l-1)//log_l
            div=log_r//g
            ans+= (c_l_max-c_l_min+div)//div
    factors=prime.find_factors(s)
    num_prime_factors=len(factors)
    prime_factors= []
    count_limit= []
    count= [0]*num_prime_factors
        prime_factors.append(k)
        count_limit.append(factors[k])
    loop=True
        p=1
            p*=f**count[i]
        if n <= p:
            ans+=9*powmod(10,p-1,M)
            ans+=M-s//p
            ans%=M
        count[0]+=1
            if limit < count[i]:
                if i == num_prime_factors - 1:
                    loop=False
                    
                count[i+1]+=1
                count[i]=0
     
    s=int(input())
    print(solve(s))
if __name__ == '__main__':
    main()