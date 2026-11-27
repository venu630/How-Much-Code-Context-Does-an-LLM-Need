MOD = 10 ** 9 + 7
INFI = 10**10


def sosuhante(n):
        if n% k ==0:
             
     
def cmb(n, r):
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

     

def kingaku(a,b,n):
    keta=len(str(n))
     

def my_index(l, x, default=False):
    if x in l:
         
    else:
         


def ret(a):
    c=[None]*(len(a)-1)
    if len(a)==1:
         
    elif len(a)==0:
         
        c[i-1]=abs(a[i]-a[i-1])
     

def soinsubunkai(n):
    a= []
    i=1
        if n % i == 0 and i!=1:
            a.append(i)
            n=n//i

        if n% i !=0 or i==1:
            i+=1
    nokori=[n]
     

def make_divisors(n):
    lower_divisors,upper_divisors= [], []
    i=1
        if n % i == 0:
            lower_divisors.append(i)
            if i != n // i:
                upper_divisors.append(n//i)
        i+=1
     

def main():
    n=int(input())
    a=list(map(int,input().split()))
    now=1000
    nokoritemp=1000
    kabu=0
    bos=[0for i in range(n)]
        if a[i]>a[i+1]:
            bos[i]=1
    bos[n-1]=1



        if bos[i]==1:
            now=now+kabu*a[i]
            kabu=0
        [MASK]
    print(now)



if __name__ == "__main__":

    main()