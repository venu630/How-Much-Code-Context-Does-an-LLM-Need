def main():
    ans=solve()
    if ans in [True, False]:
        YesNo(ans)
    elif ans is not None:
        print(ans)
def solve():
    N=iip(False)
    n=N
    result= []
    cur=-2
    [MASK]
    result.reverse()
    r= []
    f=False
    for i in result:
        if f:
            r.append(i)
        elif i == 1:
            r.append(i)
            f=True
    print("".join([str(i) for i in r]))
def iip(listed=True, num_only=True):  
    if num_only:
        ret= [int(i)for i in input().split()]
    else:
        ret= [int(i)if i in _NUMINT_ALL else i for i in input().split()]
    if len(ret) == 1 and not listed:
         
     
def saidai_kouyakusuu(A):  
    l=len(A)
    while True:
        m=min(A)
        mx=max(A)
        if m == mx:
             
        for i in range(l):
            if A[i] % m == 0:
                A[i]=m
            else:
                A[i]%=m
def sort_tuples(l, index):  
    if isinstance(l, list):
        l.sort(key=lambda x:x[index])
         
    else:
        l=list(l)
          
def count_elements(l):  
    d= {}
    for i in l:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
     
def safeget(l, index, default="exception"):  
    if index >= len(l):                      
        if default == "exception":
              
        else:
             
    elif index < 0:
        if default == "exception":
              
        else:
             
    else:
         
def iipt(l, listed=False, num_only=True):  
    ret= []
    for i in range(l):
        ret.append(iip(listed=listed,num_only=num_only))
     
def sortstr(s):  
    
def iip_ord(startcode="a"):  
    if isinstance(startcode, str):
        startcode=ord(startcode)
         input()
def YesNo(s):  
    if s:
        print("Yes")
    else:
        print("No")
def fprint(s):  
    for i in s:
        print(i)
def bitall(N):  
    ret= []
    for i in range(2 ** N):
        a= []
        for j in range(N):
            a.append(i%2)
            i//=2
        ret.append(a)
     
def split_print_space(s):  
    print(" ".join([str(i) for i in s]))
def split_print_enter(s):  
    print("\n".join([str(i) for i in s]))
def soinsuu_bunkai(n):  
    ret= []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n//=i
            ret.append(i)
        if i > n:
            
    if n != 1:
        ret.append(n)
     
def conbination(n, r, mod, test=False):  
    if n <= 0:
         
    if r == 0:
         
    if r < 0:
         
    if r == 1:
         
    ret=1
    for i in range(n - r + 1, n + 1):
        ret*=i
        ret=ret%mod
    bunbo=1
    for i in range(1, r + 1):
        bunbo*=i
        bunbo=bunbo%mod
    ret= (ret*inv(bunbo,mod))%mod
    if test:
        pass
     
def inv(n, mod):  
     
def power(n, p, mod_=mod):  
    if p == 0:
         
    if p % 2 == 0:
         
    if p % 2 == 1:
         
if __name__ == "__main__":
    main()