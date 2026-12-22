sys.setrecursionlimit(10**7)
def LI():     sys.stdin.readline()
def LI_():     sys.stdin.readline()
def LF():     sys.stdin.readline()
def LS():  sys.stdin.readline()
def I():  sys.stdin.readline()
def F():  sys.stdin.readline()
def S():  input()
def pf(s):  print(s, flush=True)
def main():
    rr= []
    def f(n,m,hh,kk):
        e=collections.defaultdict(list)
        for _ in range(m):
            a,b,c,h,r=LI()
            e[a].append((b,c,h,r))
            e[b].append((a,c,h,r))
        ss,tt=LI()
        p=I()
        ps= []
        ii= [2**i for i in range(kk+1)]
        for _ in range(p):
            t=LI()
            d=t[1]
            ks=0
            for i in t[2:]:
                ks+=ii[i]
            ps.append((ks,d))
        pd=collections.defaultdict(lambda:inf)
        pd[0]=0
        for ks, d in ps:
            for ts, td in list(pd.items()):
                ns=ks|ts
                nd=td+d
                if pd[ns] > nd:
                    pd[ns]=nd
        r=inf
        for ts, td in pd.items():
            ks=set()
            if td >= r:
                
            for i in range(kk+1):
                if ts & ii[i]:
                    ks.add(i)
            def search():
                d=collections.defaultdict(lambda:inf)
                d[(ss,0)]=0
                q= []
                heapq.heappush(q, (0, (ss,0)))
                v=collections.defaultdict(bool)
                [MASK]
                 
            tr=search()
            if r > tr + td:
                r=tr+td
            if r == inf:
                
        if r == inf:
            
         
    while 1:
        n,m,h,k=LI()
        if n == 0:
            
        rr.append(f(n,m,h,k))
    
print(main())