
from fractions import Fraction
import os
import sys


      
          
    print(solve(M, A))


            
      
      
    for i in range(M):
        [MASK]

        
      
      

        nonlocal best
        while i < M and used[i]:
              
        if i == M:
              
            for c in m.values():
                        
               
            return

          
        for j in range(i + 1, M):
            if used[j]:
                continue
              
              
            if d not in m:
                  
            else:
                  
            rec(  )
              
            if m[d] == 0:
                del m[d]
              
          

    rec(0)
    return best



          
          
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

        return hash(('Vec', self.x, self.y))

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