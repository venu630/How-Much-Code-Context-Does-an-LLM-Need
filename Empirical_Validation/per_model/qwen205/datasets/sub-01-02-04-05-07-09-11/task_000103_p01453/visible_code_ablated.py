
sys.setrecursionlimit(10**7)

def LI():     sys.stdin.readline()
def LI_():     sys.stdin.readline()
def LF():     sys.stdin.readline()
def LS():  sys.stdin.readline()
def I():  sys.stdin.readline()
def F():  sys.stdin.readline()
def S():  input()
def pf(s):  print(s, flush=True)

def bs(f, mi, ma):
    st=time.time()
    mm=-1
    mi=fractions.Fraction(mi,1)
    ma=fractions.Fraction(ma,1)
    [MASK]
         
     

def main():
    rr= []

    def f(w,h):
        a= [S()for _ in range(h)]
        si=sj=-1
                    si=i
                    sj=j
                    

        def search(sc):
            d=collections.defaultdict(lambda:inf)
            q= []
                        d[(i,j)]=0
                        heapq.heappush(q, (0, (i,j)))

            v=collections.defaultdict(bool)
                k,u=heapq.heappop(q)
                    
                v[u]=True

                    ni=u[0]+di
                    nj=u[1]+dj
                        
                    uv= (ni,nj)
                        
                    vd=k+1
                        d[uv]=vd
                        heapq.heappush(q, (vd,uv))

             

        gd=search('g')
        wd=search('*')

        cgs= []
        cws= []
                    
                    cgs.append((i,j))
                    cws.append((i,j))
        cc=len(cgs)+len(cws)
        cgc=len(cgs)
        cgw=sum([wd[(i,j)]for i,j in cgs])

        sgw= [(inf,0,0)]
            gt=gd[(i,j)]
            wt=wd[(i,j)]
            sgw.append((gt-wt,wt,gt))
        sgw.sort()
        ls=len(sgw)-1

        def ff(t):
            s=cgw
            si=bisect.bisect_left(sgw,(t,0,0))
            tc=cgc
            s2=cgw
            tc2=tc+ls-si
                s2+=sgw[i][2]
                s2+=sgw[i][1]



            av= (s2+t*tc2)/cc
             

        k=bs(ff,0,10**10)
        gt=gd[(si,sj)]
        wt=wd[(si,sj)]
        r=gt
            r=wt+k

        

        n,m=LI()
            
        rr.append(f(n,m))
        

    


print(main())