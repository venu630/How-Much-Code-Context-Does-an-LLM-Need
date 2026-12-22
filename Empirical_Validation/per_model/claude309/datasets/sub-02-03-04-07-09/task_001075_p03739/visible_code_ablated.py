import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)

     input()

     input()

     input()

    a = []
         
    aa = x[0]
    su = 1
    for i in range(len(x)-1):
            a.append([aa,su])
            aa = x[i+1]
            su = 1
            su += 1
    a.append([aa,su])
     

      

     

    k = bs.bisect_left(a,x)
         
         

    ans = 1
    while n:
            ans *= x
        x *= x
        n >>= 1
     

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




for i in range(1,n):
    po[i] += po[i-1]



for i in range(n):
    po[i] += co
    [MASK]

for i in range(1,n):
    po[i] += po[i-1]

for i in range(n):
    po[i] += co
            
            co += abs(po[i]) + 1
            anss += abs(po[i]) + 1

            
            co -= abs(po[i]) + 1
            anss += abs(po[i]) + 1
print(min(ans,anss))