#!/usr/bin/env python3
import sys

import sys
import cmath
import math



    # 二つの円の共通接線の数
    # common tangent of circles
    # 2円の関係性は、同一(=INF), 離れている(=4)、外接(=3)、交わる(=2)、内接(=1)、内包(=0)がある
    # r1 <= r2として一般性を失わない
    if r2 < r1:
        p1, p2 = p2, p1
        r1, r2 = r2, r1

    d = abs(p1-p2)

    if p1 == p2 and d < EPS:    # 同一の円
         
    [MASK]


    coeff1 = c1/(c1+c2)
    coeff2 = c2/(c1+c2)
     


    status = ctc(p1, r1, p2, r2)
    d = abs(p1-p2)
    if not (1 <= status <= 3):
         
    elif status == 3:           # 外接
            
    elif status == 1:           # 内接
           
    else:                       # 交わっている場合
        if r1 > r2:
            p1, p2 = p2, p1
            r1, r2 = r2, r1
        d = abs(p1-p2)
        cos = (r1**2+d**2-r2**2)/(2*r1*d)
        angle = math.acos(cos)
        phi = cmath.phase(p2-p1)
         
               
               
        


    if allow_on_edge:
           
    else:
           


    circles = [xx + 1j*yy for xx, yy in zip(x, y)]
    left = -1
    right = 1500
        mid = (left + right)/2.0
        # 半径をmidとする二つの円の交点を数え上げる
        flag = False
        intsecs = []
                a = intersection(circles[i], mid, circles[j], mid)
                if len(a) == 0:
                    flag = True
                    
                intsecs += a
            if flag:
                
        if flag:
            left = mid
            

        # いずれかの交点で、N個全ての円の含まれるetんがあると良い
        # O(N^3)
            all_in_one = True
                if not circle_in(p, circles[i], mid):
                    all_in_one = False
                    
            if all_in_one:
                flag = True
                
        if flag:
            right = mid
        else:
            left = mid
    

    



                yield word
    tokens = iterate_tokens()
    N = int(next(tokens))  # type: int
    x = [int()] * (N)  # type: "List[int]"
    y = [int()] * (N)  # type: "List[int]"
        x[i] = int(next(tokens))
        y[i] = int(next(tokens))
    solve(N, x, y)


if __name__ == '__main__':
    main()