sys.setrecursionlimit(10**8)
        self.n=n
        self.parents= [-1]*n
             
            self.parents[x]=self.find(self.parents[x])
             
        x=self.find(x)
        y=self.find(y)
            
            x,y=y,x
        self.parents[x]+=self.parents[y]
        self.parents[y]=x
        
         
        root=self.find(x)
              
              
         
            
            
    N=int()
    A=list(map(int,.split()))
    Q=int()
    B,C= [0]*Q, [0]*Q
        B[i],C[i]=map(int,.split())
    group= [None]*(10**5+1)
    uf=UnionFind(N)
            group[a]=i
            uf.union(i,group[a])
            group[a]=uf.find(i)
    tot=sum(A)
        [MASK]
        tot=tot-B[i]*b+C[i]*b
        
    
    main()