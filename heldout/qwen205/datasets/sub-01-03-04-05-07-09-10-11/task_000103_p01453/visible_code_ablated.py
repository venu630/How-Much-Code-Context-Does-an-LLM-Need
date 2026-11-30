sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**10
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]
    sys.stdin.readline()
    sys.stdin.readline()
    sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
 print(s, flush=True)
    st=time.time()
    mm=-1
    mi=fractions.Fraction(mi,1)
    ma=fractions.Fraction(ma,1)
    [MASK]
         
     
    rr= []
        a= [S()for _ in range(h)]
        si=sj=-1
                    si=i
                    sj=j
                    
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