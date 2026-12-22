*a,=map(int,open(0))
 input()
 input()
 input()
     input()
    input()
    input()
 input()   
 input()   
    input()
 
   
    org_inp=[];g=[[]for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
     
    mp=[1]*(w+2);found={}
        s=input()
            if char in s:
                found[char]=((i+1)*(w+2)+s.index(char)+1)
                mp_def[char]=mp_def[replacement_of_found]
        mp+=[1]+[mp_def[j]for j in s]+[1]
    mp+=[1]*(w+2)
     
 
    rt=[]
        s=[tb//(n**bt)%n for bt in range(k)];rt+=[s]
     
    if show_flg:print(*inp,end=end)
sys.stdin.readline()
        self.fac=[0]*(n+1)
        self.inv=[1]*(n+1)
        self.fac[0]=1
        self.fact(n)
            self.fac[i]=i*self.fac[i-1]%mo
            self.inv[n]*=i
            self.inv[n]%=mo
        self.inv[n]=pow(self.inv[n],mo-2,mo)
            self.inv[n-i]=self.inv[n-i+1]*(n-i+1)%mo
        
         
         
        if y<0 or y>x:
             
         
        self.n=n
        self.ide_ele=ide_ele=ide
        self.num=num=2**(n-1).bit_length()
        self.seg=seg=[self.ide_ele]*2*self.num
        self.lazy=lazy=[self.ide_ele]*2*self.num
        self.segfun=segfun=function
            self.seg[i+self.num-1]=init_val
            self.seg[i]=self.segfun(self.seg[2*i+1],self.seg[2*i+2])
        k+=self.num-1
        self.seg[k]=x
            k= (k-1)//2
            self.seg[k]=self.segfun(self.seg[k*2+1],self.seg[k*2+2])
    
        if lazy[k]!=0:
            node[k]+=lazy[k]
            if(r-l>1):
                lazy[2*k+1]+=lazy[k]//2
                lazy[2*k+2]+=lazy[k]//2
        lazy[k]=0
        if q<=p:
             
        p+=self.num-1
        q+=self.num-2
        res=self.ide_ele
            if p&1 == 0:
                res=self.segfun(res,self.seg[p])
            if q&1 == 1:
                res=self.segfun(res,self.seg[q])
                q-=1
            p=p//2
            q= (q-1)//2
        if p == q:
            res=self.segfun(res,self.seg[p])
        else:
            res=self.segfun(self.segfun(res,self.seg[p]),self.seg[q])
         
        if q<=p:
             
        p+=self.num-1
        q+=self.num-2
        res=self.ide_ele
            if p&1 == 0:
                res=self.segfun(res,self.seg[p])
            if q&1 == 1:
                res=self.segfun(res,self.seg[q])
                q-=1
            p=p//2
            q= (q-1)//2
        if p == q:
            res=self.segfun(res,self.seg[p])
        else:
            res=self.segfun(self.segfun(res,self.seg[p]),self.seg[q])
         
        rt=self.seg[self.num-1:self.num-1+self.n]
         
        if init:
            self.stdin(inp_size)
        
        if inp_size==None:
            self.size=int(input())
        else:
            self.size=inp_size
        self.edges,_=GI(self.size,self.size-1)
        
        self.size=len(ls)+1
        self.edges,_=GI(self.size,self.size-1,ls)
        
         
        q=deque()
        q.append(x)
        v=[-1]*self.size
        v[x]=root_v
            c=q.pop()
                if v[nb]==-1:
                    q.append(nb)
                    v[nb]=func(v[c],nb,d)
         
        q=deque()
        q.append((-1,x))
        v=[None]*self.size
        v[x]=root_v
        et=[]
            cb,ce=q.pop()
            et.append(ce)
                if v[nb]==None:
                    q.append((nb,ce))
                    q.append((ce,nb))
                    v[nb]=func(v[ce],nb,d)
        vid=[[-1,-1]for i in range(self.size)]
            if vid[j][0]==-1:
                vid[j][0]=i
            else:
                vid[j][1]=i
         
        self.st=SegTree(self.size*2-1,func=min,ide=inf)
            self.st.update(i,j)
        self.LCA_init_stat==True
        
        if self.LCA_init_stat==False:
            depth,et,vid=self.EulerTour(root)
            self.LCA_init(depth,et)
         
    x,y=LI_()
    print(v[x]+v[y])