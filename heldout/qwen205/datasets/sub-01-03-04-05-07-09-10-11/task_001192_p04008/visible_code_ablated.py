input = sys.stdin.readline
N,K=map(int,input().split())
a=list(map(int,input().split()))
  print(int(a[0] != 1))
  exit(0)
res = 0
  a[0]=1
  res+=1
e = dd(set)
  e[a[i]].add(i+1)
Q = dq([1])
d = [float("inf")] * (N + 1)
d[1] = 0
  p=Q.popleft()
      d[q]=d[p]+1
      Q.append(q)
eulbase = pow(10, 6)
euler = []
depth = [0] * (N + 1)
table = [0] * (N + 1)
  global euler
  global depth
  global table
  table[x]=len(euler)
  depth[x]=d
  euler.append(d*eulbase+x)
    
    eulerdfs(y,d+1)
    euler.append(d*eulbase+x)
table[euler[i]%eulbase]=i
eulerdfs(1,0)
     
    self.ide_ele=ide_ele
    self.num=2** (n-1).bit_length()
    self.seg= [self.ide_ele]*2*self.num
      self.seg[i+self.num-1]=init_val[i]
      self.seg[i]=self.segfunc(self.seg[2*i+1],self.seg[2*i+2])
    k+=self.num-1
    self.seg[k]=x
      k= (k-1)//2
      self.seg[k]=self.segfunc(self.seg[k*2+1],self.seg[k*2+2])
       
    p+=self.num-1
    q+=self.num-2
    res=self.ide_ele
        res=self.segfunc(res,self.seg[p])
        res=self.segfunc(res,self.seg[q])
        q-=1
      p=p//2
      q= (q-1)//2
      res=self.segfunc(res,self.seg[p])
      res=self.segfunc(self.segfunc(res,self.seg[p]),self.seg[q])
     
     
    self.ide_ele=ide_ele
    self.num=2** (n-1).bit_length()
    self.seg= [self.ide_ele]*2*self.num
      self.seg[i+self.num-1]=init_val[i]
      self.seg[i]=self.segfunc(self.seg[2*i+1],self.seg[2*i+2])
    k+=self.num-1
    self.seg[k]=x
      k= (k-1)//2
      self.seg[k]=self.segfunc(self.seg[k*2+1],self.seg[k*2+2])
       
    p+=self.num-1
    q+=self.num-2
    res=self.ide_ele
        res=self.segfunc(res,self.seg[p])
        res=self.segfunc(res,self.seg[q])
        q-=1
      p=p//2
      q= (q-1)//2
      res=self.segfunc(res,self.seg[p])
      res=self.segfunc(self.segfunc(res,self.seg[p]),self.seg[q])
     
euler.pop()
minseg = minSegTree(len(euler), N * eulbase, euler)
maxseg = maxSegTree(len(euler), 0, euler)
ex = dd(list)
  ok=i+1
  ng=len(euler)+1
    m= (ok+ng)//2
    ok=m
    ng=m
  ex[i].append((ok,1))
  ex[i].append((i-1,0))
    self.e=e
    self.n=n
    d= [float("inf")]* (self.n+1)
    vis=set()
    d[s]=0
    h= [s]
    [MASK]
     
dij = dijkstra(len(euler), ex)
print(dij.path(0, len(euler)) - 1 + res)