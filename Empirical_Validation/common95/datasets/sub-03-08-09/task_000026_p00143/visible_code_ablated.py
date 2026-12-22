"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0143

"""
import sys
from sys import stdin
input = stdin.readline
from math import sqrt, atan2, acos, sin, cos


      

        if isinstance(x, tuple):
              
              
        else:
              
              

        return Point(self.x + other.x, self.y + other.y)

        return Point(self.x - other.x, self.y - other.y)

        return Point(other * self.x, other * self.y)

        return Point(self.x / other, self.y / other)

        if self.x == other.x:
            return self.y < other.y
        else:
            return self.x < other.x

        from math import fabs
        if fabs(self.x - other.x) < Point.epsilon and fabs(self.y - other.y) < Point.epsilon:
            return True
        else:
            return False

        return self.x * self.x + self.y * self.y

        return sqrt(self.norm())

            
            
        [MASK]

            
            
           
          
        return s.p1 + base * r

          
        return self + (proj - self)*2

        if Vector.dot(s.p2-s.p1, self-s.p1) < 0.0:
            return abs(self - s.p1)
        if Vector.dot(s.p1-s.p2, self-s.p2) < 0.0:
            return abs(self - s.p2)
        return abs(Vector.cross(s.p2-s.p1, self-s.p1) / abs(s.p2-s.p1))


        if isinstance(x, tuple):
              
              
        elif isinstance(x, Point):
              
              
        else:
              
              

        return Vector(self.x + other.x, self.y + other.y)

        return Vector(self.x - other.x, self.y - other.y)

        return Vector(other * self.x, other * self.y)

        return Vector(self.x / other, self.y / other)

    @classmethod
        return a.x * b.x + a.y * b.y

    @classmethod
        return a.x * b.y - a.y * b.x

    @classmethod
        return abs(Vector.dot(a, b)) < Vector.epsilon

    @classmethod
        return abs(Vector.cross(a, b)) < Vector.epsilon


        if isinstance(p1, Point):
              
              
        elif isinstance(p1, tuple):
               
               

              
              
        return ans1 <= 0 and ans2 <= 0

            
           
           
              
        return self.p1 + (self.p2 - self.p1) * t

        if self.intersect(s):
            return 0.0
          
          
          
          
        return min(d1, d2, d3, d4)


    @classmethod
            
            
        return Vector.is_orthogonal(a, b)

    @classmethod
            
            
        return Vector.is_parallel(a, b)


    pass


        if isinstance(x, Point):
              
              
        elif isinstance(x, tuple):
               
              

        if isinstance(s, Segment):
              
                    
                    
            return pr + e * base, pr - e * base
        elif isinstance(s, Cirle):
              
                
                              
                   
               
               
            return self.c + temp1, self.c + temp2

          
          
          

           
           
           
        return l1, l2, l3

            
            
        return sqrt(z * (z-a)*(z-b)*(z-c))

           
           
           
        if (t1 < 0 and t2 < 0 and t3 < 0) or t1 > 0 and t2 > 0 and t3 > 0:
            return True
        else:
            return False


      input()
    for _ in range(n):
                    input()
               
           
           
          
          
        if result_k != result_s:
            print('OK')
        else:
            print('NG')


if __name__ == '__main__':
    main(sys.argv[1:])