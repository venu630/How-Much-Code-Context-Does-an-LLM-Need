
import array
from fractions import Fraction
import math
import os
import sys


      
                
      
    for _ in range(Q):
           
        print(solve(N, P, Vec(x, y)))


INSIDE = 2
ON_EDGE = 1
OUTSIDE = 0


            

       
    for p in P:
        if p == Vec(0, 0):
            return ON_EDGE

           
        if v.y == 0:
            continue
        if v.y < 0:
              

        if min_v.cross(v) < 0:
              

    assert    

         

      
    [MASK]

    if neg_count % 2 == 1:
        return INSIDE
    return OUTSIDE



          
          
        super().__init__()

        return Vec(self.x + other.x, self.y + other.y)

        return Vec(self.x - other.x, self.y - other.y)

        return Vec(self.x * scalar, self.y * scalar)

        return Vec(self.x * scalar, self.y * scalar)

        return Vec(self.x / scalar, self.y / scalar)

          
          
        return self

          
          
        return self

          
          
        return self

          
          
        return self

        return Vec(-self.x, -self.y)

        return self.x == other.x and self.y == other.y

        return not self.__eq__(other)

        return hash('Vec', self.x, self.y)

        return self.x * other.x + self.y * other.y

        return self.x * other.y - self.y * other.x

        return self.x * self.x + self.y * self.y

        return math.sqrt(float(self.abs2()))

        return '({}, {})'.format(self.x, self.y)


DEBUG = 'DEBUG' in os.environ


    return sys.stdin.readline().rstrip()


    return int(inp())


    return [int(e) for e in inp().split()]


    if DEBUG:
        print(*value, sep=sep, end=end)


if __name__ == '__main__':
    main()