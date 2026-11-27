
import array
from fractions import Fraction
import math
import os
import sys


    N = read_int()
    P = [Vec(x, y) for x, y in [read_ints() for _ in range(N)]]
    Q = read_int()
    for _ in range(Q):
        x, y = read_ints()
        print(solve(N, P, Vec(x, y)))


INSIDE = 2
ON_EDGE = 1
OUTSIDE = 0


    P = [p - A for p in P]

    min_v = Vec(-1, 0)
    for p in P:
        if p == Vec(0, 0):
             

        v = Vec(p.x, p.y)
        if v.y == 0:
            
        if v.y < 0:
            v = -v

        if min_v.cross(v) < 0:
            min_v = v

    assert min_v != Vec(-1, 0)

    u = min_v + Vec(1, 0)

    neg_count = 0
    [MASK]

    if neg_count % 2 == 1:
         
     



        self.x = x
        self.y = y
        super().__init__()

              

              

              

              

              

        self.x += other.x
        self.y += other.y
         

        self.x -= other.x
        self.y -= other.y
         

        self.x *= scalar
        self.y *= scalar
         

        self.x /= scalar
        self.y /= scalar
         

          

               

          

           

               

               

               

         

           


DEBUG = 'DEBUG' in os.environ


     sys.stdin.readline()


     


         


    if DEBUG:
        print(*value, sep=sep, end=end)


if __name__ == '__main__':
    main()