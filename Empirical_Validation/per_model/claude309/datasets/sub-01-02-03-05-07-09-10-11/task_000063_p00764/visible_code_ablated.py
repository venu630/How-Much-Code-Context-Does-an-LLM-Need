sys.setrecursionlimit(10**7)
    sys.stdin.readline()
    sys.stdin.readline()
    sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
 print(s, flush=True)
    x1,y1=a1
    x2,y2=a2
    x3,y3=b1
    x4,y4=b2
    tc= (x1-x2)*(y3-y1)+(y1-y2)*(x1-x3)
    td= (x1-x2)*(y4-y1)+(y1-y2)*(x1-x4)
     
      
      
     
     
    ax,ay,ar=ap
    bx,by,br=bp
    d=distance(ax,ay,bx,by)
    if d > ar + br or d < abs(ar - br):
         
    ac=math.acos((ar**2+d**2-br**2)/ (2*ar*d))
    t=math.atan2(by-ay,bx-ax)
    r1=polar(ar,t+ac)
    r2=polar(ar,t-ac)
      
    rr= []
        a= [LI()for _ in range(n)]
        inters= []
            inters.append(intersection_c(a[i],a[i+1]))
        dp= [[inf]*2for _ in range(n-1)]
        s=a[0][:2]
        rt=a[-1][:2]
        rf=True
            if not kosa(s,rt,inters[k][0],inters[k][1]):
                rf=False
                
        if rf:
             
        [MASK]
        r=inf
                s=inters[i][j]
                sd=dp[i][j]
                        t=inters[k][l]
                        f=True
                            if not kosa(s,t,inters[m][0], inters[m][1]):
                                f=False
                                
                        if f:
                            nd=sd+distance_p(s,t)
                            if dp[k][l] > nd:
                                dp[k][l]=nd
                t=a[-1][:2]
                f=True
                    if not kosa(s,t,inters[k][0], inters[k][1]):
                        f=False
                        
                if f:
                    nd=sd+distance_p(s,t)
                    if r > nd:
                        r=nd
        
        n=I()
        if n == 0:
            
        rr.append(f(n))
    
print(main())