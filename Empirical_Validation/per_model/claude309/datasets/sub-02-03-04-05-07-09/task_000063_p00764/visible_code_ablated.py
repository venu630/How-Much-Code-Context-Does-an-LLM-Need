import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)

     sys.stdin.readline()
     sys.stdin.readline()
     sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
 print(s, flush=True)

    x1,y1 = a1
    x2,y2 = a2
    x3,y3 = b1
    x4,y4 = b2

    tc = (x1-x2)*(y3-y1)+(y1-y2)*(x1-x3)
    td = (x1-x2)*(y4-y1)+(y1-y2)*(x1-x4)
       

       

       

        

          

    ax,ay,ar = ap
    bx,by,br = bp
    d = distance(ax,ay,bx,by)
         

    ac = math.acos((ar**2 + d**2 - br**2) / (2 * ar * d))
    t = math.atan2(by - ay, bx - ax)
    r1 = polar(ar, t + ac)
    r2 = polar(ar, t - ac)
        

    rr = []

        a = [LI() for _ in range(n)]
        inters = []
            inters.append(intersection_c(a[i], a[i+1]))
        dp = [[inf]*2 for _ in range(n-1)]
        s = a[0][:2]
        rt = a[-1][:2]
        rf = True
                rf = False
                
             

        [MASK]

        r = inf
                s = inters[i][j]
                sd = dp[i][j]
                        t = inters[k][l]
                        f = True
                                f = False
                                
                            nd = sd + distance_p(s,t)
                                dp[k][l] = nd
                t = a[-1][:2]
                f = True
                        f = False
                        
                    nd = sd + distance_p(s,t)
                        r = nd
         

        n = I()
            
        rr.append(f(n))

     


print(main())