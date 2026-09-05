import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
input = sys.stdin.readline
mod = 10**9+7
Max = sys.maxsize
def l(): 
     input()
def m(): 
     input()
def onem(): 
     input()
def s(x): 
    a= []
         
    aa=x[0]
    su=1
    for i in range(len(x)-1):
            a.append([aa,su])
            aa=x[i+1]
            su=1
            su+=1
    a.append([aa,su])
     
def jo(x): 
     
def max2(x): 
     
def In(x,a): 
    k=bs.bisect_left(a,x)
         
         

def pow_k(x, n):
    ans=1
    while n:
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

def Topo_sort(x,y):
    co=cl.Counter(n for m in x.values()for n in m)
    S=cl.deque([i for i in range(y)if co[i]==0])
    while S:
        n=S.popleft()
        yield n
        for i in x[n]:
            co[i]-=1
                S.append(i)
    """
    if sum(co.values()) != 0:
        print(1)
        exit()
    else:
        print(0)
        exit()
    """








n,k = m()

g = cl.defaultdict(set)

gb = cl.defaultdict(set)
for i in range(k):
    a,b=m()
    a-=1
    b-=1
    g[a].add(b)
    gb[b].add(a)

ans = [None for i in range(n)]

for opt in range(n):
    for start in g[opt]:
        cost= [-1]*n
        cost[start]=0
        de= [start]
        po= []
        fl=True

        [MASK]

            p=opt
            ans= [p+1]
            while p != start:
                for e in gb[p]:
                        p=e
                        ans.append(p+1)
                        
    print(-1)
    print(len(ans))
    for i in ans:
        print(i)