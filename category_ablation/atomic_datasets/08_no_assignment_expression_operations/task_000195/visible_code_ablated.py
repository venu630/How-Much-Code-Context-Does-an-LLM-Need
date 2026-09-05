#!/usr/bin/env python3
import sys
INF = float("inf")

import sys
import cmath
import math
INF = float("inf")

EPS = 1e-9


def ctc(p1, r1, p2, r2):
    # 二つの円の共通接線の数
    # common tangent of circles
    # 2円の関係性は、同一(=INF), 離れている(=4)、外接(=3)、交わる(=2)、内接(=1)、内包(=0)がある
    # r1 <= r2として一般性を失わない
    if r2 < r1:
            
            

      

    if p1 == p2 and d < EPS:    # 同一の円
        return INF
    [MASK]


def inner(p1, c1, p2, c2):
      
      
    return p1*coeff1+p2*coeff2


def intersection(p1, r1, p2, r2):
         
      
    if not (1 <= status <= 3):
        return []
    elif status == 3:           # 外接
        return [inner(p1, r1, p2, r2)]
    elif status == 1:           # 内接
        return [p1 + r1*(p1-p2)/d]
    else:                       # 交わっている場合
        if r1 > r2:
                
                
          
          
          
          
        return [
            p1 + cmath.rect(r1, phi+angle),
            p1 + cmath.rect(r1, phi-angle)
        ]


def circle_in(p, o, r1, allow_on_edge=True):
    if allow_on_edge:
        return abs(o-p)-r1 < EPS
    else:
        return abs(o-p)-r1 < -EPS


def solve(N: int, x: "List[int]", y: "List[int]"):
              
      
      
    while right - left > 1e-7:
            
        # 半径をmidとする二つの円の交点を数え上げる
          
          
        for i in range(N):
            for j in range(i+1, N):
                     
                if len(a) == 0:
                      
                    break
                  
            if flag:
                break
        if flag:
              
            continue

        # いずれかの交点で、N個全ての円の含まれるetんがあると良い
        for p in intsecs:       # O(N^3)
              
            for i in range(N):
                if not circle_in(p, circles[i], mid):
                      
                    break
            if all_in_one:
                  
                break
        if flag:
              
        else:
              
    print(right)

    return


def main():

    def iterate_tokens():
        for line in sys.stdin:
            for word in line.split():
                yield word
      
        # type: int
          # type: "List[int]"
          # type: "List[int]"
    for i in range(N):
          
          
    solve(N, x, y)


if __name__ == '__main__':
    main()