sys.setrecursionlimit(10**7)
    sys.stdin.readline()
    sys.stdin.readline()
    sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
 print(s, flush=True)
    x1,y1,_=a1
    x2,y2,_=a2
    x3,y3,_=b1
    x4,y4,_=b2
    tc= (x1-x2)*(y3-y1)+(y1-y2)*(x1-x3)
    td= (x1-x2)*(y4-y1)+(y1-y2)*(x1-x4)
     
      
      
    x1,y1,_=p1
    x2,y2,_=p2
    x3,y3,_=p3
    ax=x2-x1
    ay=y2-y1
    bx=x3-x1
    by=y3-y1
    r= (ax*bx+ay*by)/ (ax*ax+ay*ay)
         
         
     
    rr= []
        a= [S()for _ in range(n)]
        b= []
        [MASK]
        a=b
        n=len(b)
        d= [[0]*n for _ in range(n)]
            ai=a[i]
                    
                aj=a[j]
                        d[i][j]=k
        ii= [2**i for i in range(n)]
        q=collections.defaultdict(int)
            q[(ii[i],i)]=0
            nq=collections.defaultdict(int)
                t=ii[i]
                        
                    key= (k[0]|t,i)
                    nv=v+d[k[1]][i]
                        nq[key]=nv
            q=nq
        fr=max(q.values())
         
        n=I()
            
        rr.append(f(n))
    
print(main())