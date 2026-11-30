sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**13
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
            n=len(na)
            n=na
        i=1
            i+=1
        self.D=default
        self.H=i
        self.N=2**i
            self.A= [default]* (self.N)+na+ [default]* (self.N-n)
                self.A[i]=func(self.A[i*2],self.A[i*2+1])
            self.A= [default]* (self.N*2)
        self.F=func
         
        i+=self.N
        self.A[i]=x
            i=i//2
            self.A[i]=self.merge(self.A[i*2],self.A[i*2+1])
         
         
        A=self.A
        l=a+self.N
        r=b+self.N
        res=self.D
                res=self.merge(res,A[l])
                l+=1
                r-=1
                res=self.merge(res,A[r])
            l>>=1
            r>>=1
         
    rr= []
            x,y,lab=a
             
        a= [_f(LS())for _ in range(m)]
        e=collections.defaultdict(list)
            e[y].append((x,1))
            d=collections.defaultdict(lambda:inf)
            d[s]=0
            q= []
            heapq.heappush(q, (0,s))
            v=collections.defaultdict(bool)
            [MASK]
             
        d=search(g)
            
        e=collections.defaultdict(list)
        ee= [['']*n for _ in range(n)]
                
            e[x].append((y,lab))
            ee[x][y]=lab
        ml=0
            vl=max(map(lambda x:len(x[1]),v))
            ml+=vl
        ml=ml*2+2
            d=collections.defaultdict(lambda:None)
            d[(s,0)]=''
            q= []
            heapq.heappush(q, ('', (s,0)))
            v=collections.defaultdict(bool)
                k,u=heapq.heappop(q)
                    
                v[u]=True
                    vd=k+ud
                    vl=len(vd)
                        
                    uv= (uv,vl)
                        
                        d[uv]=vd
                        heapq.heappush(q, (vd,uv))
                   
        dg=search2(s,g)
            
         
        n,m,s,g=LI()
            
        rr.append(f(n,m,s,g))
    
print(main())