import sys
INF = float("inf")

import sys
import cmath
import math
INF = float("inf")

EPS = 1e-9


        p1, p2 = p2, p1
        r1, r2 = r2, r1

    d = abs(p1-p2)

    
         
    [MASK]


    coeff1 = c1/(c1+c2)
    coeff2 = c2/(c1+c2)
     


    status = ctc(p1, r1, p2, r2)
    d = abs(p1-p2)
         
    
            
    
           
    
            p1, p2 = p2, p1
            r1, r2 = r2, r1
        d = abs(p1-p2)
        cos = (r1**2+d**2-r2**2)/(2*r1*d)
        angle = math.acos(cos)
        phi = cmath.phase(p2-p1)
         
               
               
        


           
           


    circles = [xx + 1j*yy for xx, yy in zip(x, y)]
    left = -1
    right = 1500
    while right - left > 1e-7:
        mid = (left + right)/2.0
        flag = False
        intsecs = []
        for i in range(N):
            for j in range(i+1, N):
                a = intersection(circles[i], mid, circles[j], mid)
                    flag = True
                    
                intsecs += a
                
            left = mid
            

        for p in intsecs:       
            all_in_one = True
            for i in range(N):
                    all_in_one = False
                    
                flag = True
                
            right = mid
            left = mid
    print(right)

    



        for line in sys.stdin:
            for word in line.split():
                yield word
    tokens = iterate_tokens()
    N = int(next(tokens))  
    x = [int()] * (N)  
    y = [int()] * (N)  
    for i in range(N):
        x[i] = int(next(tokens))
        y[i] = int(next(tokens))
    solve(N, x, y)


    main()