
        a,b=b,a%b
     
    "Miller Rabin primality test. 2 <= n <= 2 ** 64 is required"
         
    d=n-1
    r= (d&-d).bit_length()-1
    d>>=r
                witnesses= [2]
                witnesses= [31,73]
                witnesses= [2,7,61]
                witnesses= [2,3,5,7,11]
        [MASK]
        x=pow(a,d,n)
            
            x*=x
            x%=n
                
             
     
@lru_cache()
    "Find a non-trivial factor of n by using Pollard's rho algorithm."
    m=int(n**0.125)+1
    c=1
        y=1
        r=1
        q=1
        g=1
            x=y
                y= (y*y+c)%n
                ys=y
                    y= (y*y+c)%n
                    q=q* (x-y)%n
                g=gcd(q,n)
                    
            
                ys=y
                    y= (y*y+c)%n
                    q=q* (x-y)%n
                g=gcd(q,n)
            r*=2
            g=1
                ys= (ys*ys+c)%n
                g=gcd(x-ys,n)
            c+=1
        
             
    """
    引数 n の素因数分解をして、素因数を昇順に格納したリストを返す。
    ex. fac_small(60) == [2, 2, 3, 5]
    計算量は O(n ^ 1/4) 程度。
    """
         
         
    ret= []
                ret.append(p)
                n//=p
                 
        f=find_factor(n)
                ret.append(f)
                n//=f
            ret.append(n//f)
            n=f
             
         
        ret.append(n)
         
input()
    f=factors[index]
    tmp=f
    index+=1
        tmp*=f
        index+=1
    rps.append(tmp)
    x=1
            x*=rps[j]
    y=N//x
    m=pow(x,-1,y)
    n= (m*x+1)//y
        m+=y
        n+=x
    k=min(m*x,k)
        k-=1
print(k)