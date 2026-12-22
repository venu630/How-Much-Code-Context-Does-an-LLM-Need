        if n% k ==0:
             
     
    if n - r < r: r=n-r
    if r == 0:  
    if r == 1:  
    numerator= [n-r+k+1for k in range(r)]
    denominator= [k+1for k in range(r)]
        pivot=denominator[p-1]
        if pivot > 1:
            offset= (n-r)%p
                numerator[k-offset]/=pivot
                denominator[k]/=pivot
    result=1
        if numerator[k] > 1:
            result*=int(numerator[k])
     
    keta=len(str(n))
     
    if x in l:
         
    else:
         
    c=[None]*(len(a)-1)
    if len(a)==1:
         
    elif len(a)==0:
         
        c[i-1]=abs(a[i]-a[i-1])
     
    a= []
    i=1
        if n % i == 0 and i!=1:
            a.append(i)
            n=n//i
        if n% i !=0 or i==1:
            i+=1
    nokori=[n]
     

    a=set()
    i=1
        a.add(m[n])
        n=n//m[n]
    nokori=n
    a.add(nokori)
     
    lower_divisors,upper_divisors= [], []
    i=1
        if n % i == 0:
            lower_divisors.append(i)
            if i != n // i:
                upper_divisors.append(n//i)
        i+=1
     

    b=[i for i in range(n+1)]
        j=1
        temp=i*j
            b[temp]=min(i,b[temp])
            temp+=i
     
    s=int(input())
    ans=0
    [MASK]
    print(ans%MOD)
if __name__ == "__main__":
    main()