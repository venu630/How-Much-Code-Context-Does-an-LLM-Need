
sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**13
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def LI():     sys.stdin.readline()
def LI_():     sys.stdin.readline()
def LF():     sys.stdin.readline()
def LS():  sys.stdin.readline()
def I():  sys.stdin.readline()
def F():  sys.stdin.readline()
def S():  input()
def pf(s):  print(s, flush=True)

eps = 1e-4
def bsa(f, mi, ma):
    mm=-1
    while ma > mi + eps:
        mm= (ma+mi)/2.0
            mi=mm+eps
            ma=mm
         
     

def main():
    rr= []

    def f(w,h):
        a= [['.']* (w+2)]+ [['.']+ [c for c in S()]+ ['.']for _ in range(h)]+ [['.']* (w+2)]
        sf= [[None]*(w+2)for _ in range(h+1)]+ [[0]* (w+2)]
        bs= []
        bi=0
        for i in range(1,h+1):
            for j in range(1,w+1):
                    
                bi+=1
                c=a[i][j]
                q= []
                q.append((i,j))
                sf[i][j]=bi
                qt=0
                [MASK]
                bs.append(q)

        def _f(i):
            l=inf
            r=-inf
            bt=set()
            tt=set()
            bi=bs[i-1]
            wd=collections.defaultdict(int)
            for si,sj in bi:
                wd[sj]+=1
                c=sf[si+1][sj]
                    bt.add(c)
                        l=sj
                        r=sj
                c=sf[si-1][sj]
                    tt.add(c)
                
            for ti in tt:
                td=_f(ti)
                    
                for k in td.keys():
                    wd[k]+=td[k]
            def __f(j):
                w=0
                for k in wd.keys():
                    w+= (k-j)*wd[k]
                 

            w=bsa(__f,0,11)+0.5
                
             

        bti=-1
        for j in range(1,w+1):
                bti=sf[-2][j]
        r=_f(bti)
            
        

    while 1:
        n,m=LI()
            
        rr.append(f(n,m))

    


print(main())