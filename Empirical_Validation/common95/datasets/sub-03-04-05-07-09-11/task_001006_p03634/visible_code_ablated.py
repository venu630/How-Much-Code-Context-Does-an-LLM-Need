import sys,bisect,string,math,time,functools,random
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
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
                found[char]=((i+1)*(w+2)+s.index(char)+1)
                mp_def[char]=mp_def[replacement_of_found]
        mp+=[1]+[mp_def[j]for j in s]+[1]
    mp+=[1]*(w+2)
     
 
    rt=[]
        s=[tb//(n**bt)%n for bt in range(k)];rt+=[s]
     
    print(*inp,end=end)

YN=['YES','NO'];Yn=['Yes','No']
mo=10**9+7
inf=float('inf')
l_alp=string.ascii_lowercase
input=lambda:sys.stdin.readline().rstrip()

        self.fac=[0]*(n+1)
        self.inv=[1]*(n+1)
        self.fac[0]=1
        self.fact(n)
            self.fac[i]=i*self.fac[i-1]%mo
            self.inv[n]*=i
            self.inv[n]%=mo
        self.inv[n]=pow(self.inv[n],mo-2,mo)
            self.inv[n-i]=self.inv[n-i+1]*(n-i+1)%mo
        
    
         
        
         

             
         

show_flg=False
show_flg=True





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
        
        
    
            node[k]+=lazy[k]
                lazy[2*k+1]+=lazy[k]//2
                lazy[2*k+2]+=lazy[k]//2

        lazy[k]=0
        
             
        p+=self.num-1
        q+=self.num-2
        res=self.ide_ele
                res=self.segfun(res,self.seg[p])
                res=self.segfun(res,self.seg[q])
                q-=1
            p=p//2
            q= (q-1)//2
            res=self.segfun(res,self.seg[p])
            res=self.segfun(self.segfun(res,self.seg[p]),self.seg[q])
         
    
             
        p+=self.num-1
        q+=self.num-2
        res=self.ide_ele
                res=self.segfun(res,self.seg[p])
                res=self.segfun(res,self.seg[q])
                q-=1
            p=p//2
            q= (q-1)//2
            res=self.segfun(res,self.seg[p])
            res=self.segfun(self.segfun(res,self.seg[p]),self.seg[q])
         


        rt=self.seg[self.num-1:self.num-1+self.n]
         

            self.stdin(inp_size)
        

            self.size=int(input())
            self.size=inp_size
        self.edges,_=GI(self.size,self.size-1)
        
    
        self.size=len(ls)+1
        self.edges,_=GI(self.size,self.size-1,ls)
        

         

        q=deque()
        q.append(x)
        v=[-1]*self.size
        v[x]=root_v
            c=q.pop()
                    q.append(nb)
                    v[nb]=func(v[c],nb,d)
         

        q=deque()
        q.append((-1,x))
        v=[None]*self.size
        v[x]=root_v
        et=[]
            cb,ce=q.pop()
            et.append(ce)
                    q.append((nb,ce))
                    q.append((ce,nb))
                    v[nb]=func(v[ce],nb,d)
        vid=[[-1,-1]for i in range(self.size)]
                vid[j][0]=i
                vid[j][1]=i
         
    
        self.st=SegTree(self.size*2-1,func=min,ide=inf)
            self.st.update(i,j)
        self.LCA_init_stat==True
        
    
            depth,et,vid=self.EulerTour(root)
            self.LCA_init(depth,et)
         


n=I()
tr=Tree(n)

q,k=LI()
v=tr.dfs(k-1)
    x,y=LI_()
    print(v[x]+v[y])