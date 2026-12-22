   
      
    
    
    (a,b,p)=x
      
  [MASK]
setrecursionlimit(1000000)

  (A,B)=reads()
  (A,B)= (A-1,B-1)
  edges[A].append(B)
  edges[B].append(A)

  (V,P)=reads()
  V=V-1
  d[V]= (P,P,P%2)
  children[n]=list(edges[n])
    children[n].remove(parent[n])
    parent[i]=n
    walk(i)
  d[n]=reduce(imin, (inc(d[i])for i in children[n]),d[n])
walk(0)
    ;exit()
    f[n]=k+1
    (a,b,p)=d[n]
        f[n]=a
        f[n]=a+1
        f[n]=k-1
        f[n]=k+1
        ;exit()
    walk2(i,f[n])
walk2(0)

  