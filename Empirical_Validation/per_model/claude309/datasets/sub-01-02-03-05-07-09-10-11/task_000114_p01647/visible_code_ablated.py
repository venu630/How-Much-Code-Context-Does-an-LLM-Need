     
    es= []
        es.append(((i+j)%13)+2)
    xs=tuple(sorted(es))
    c_mp[xs]=es[-1]
    xs= [b for a,b in p]
    xs.sort()
    key=tuple(xs)
    mp= {}
        mp[x]=mp.get(x,0)+1
    ys=sorted(mp.items(),key=lambda x: (x[1],x[0]),reverse=True)
    m=p[0][0]
    s= (all(a==m for a,b in p))
    if s and xs == [10, 11, 12, 13, 14]:
         
    if s and key in c_mp:
         
    if ys[0][1] == 4:
        p,q=ys
          
    if ys[0][1] == 3 and ys[1][1] == 2:
        p,q=ys
          
    if s:
         
    if key in c_mp:
         
    if ys[0][1] == 3:
        p,q0,q1=ys
          
    if ys[0][1] == 2 and ys[1][1] == 2:
        p0,p1,q=ys
          
    if ys[0][1] == 2:
        p,q0,q1,q2=ys
          
     
    k=None
        r=calc(p)
        if k is None or k < r:
            k=r
     
    PA=select(A+C)
    PB=select(B+C)
     
    s=readline().strip()
    if s == "#":
         
    *A,=map(conv,s.split())
    *B,=map(conv,readline().split())
    *C,=map(conv,readline().split())
    E= [[1]*15for i in range(4)]
        E[p][q]=0
    cnt=su=0
        [MASK]
    write("%.16f\n" % (cnt / su))
     
    ...