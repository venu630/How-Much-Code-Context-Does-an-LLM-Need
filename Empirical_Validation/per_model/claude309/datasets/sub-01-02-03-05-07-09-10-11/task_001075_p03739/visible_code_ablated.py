sys.setrecursionlimit(100000)

     input()

     input()

     input()

    a= []
    if len(x) == 0:
         
    aa=x[0]
    su=1
        if aa != x[i+1]:
            a.append([aa,su])
            aa=x[i+1]
            su=1
        else:
            su+=1
    a.append([aa,su])
     

     

     

    k=bs.bisect_left(a,x)
    if k != len(a) and a[k] ==  x:
         
    else:
         
    ans=1
        if n % 2:
            ans*=x
        x*=x
        n>>=1
     
"""
def nibu(x,n,r):
    ll = 0
    rr = r
    while True:
        mid = (ll+rr)//2
    if rr == mid:
        return ll
    if (ここに評価入れる):
        rr = mid
    else:
        ll = mid+1
"""
    po[i]+=po[i-1]
    po[i]+=co
    [MASK]
    po[i]+=po[i-1]
    po[i]+=co
    if i % 2 != 0:
        if po[i] > 0:
            
        else:
            co+=abs(po[i])+1
            anss+=abs(po[i])+1
    else:
        if po[i] < 0:
            
        else:
            co-=abs(po[i])+1
            anss+=abs(po[i])+1
print(min(ans,anss))