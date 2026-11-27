"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0143

"""
import sys
from sys import stdin
input = stdin.readline
from math import sqrt, atan2, acos, sin, cos


class Point(object):
      

    def __init__(self, x=0.0, y=0.0):
              
              
              
              

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return Point(other * self.x, other * self.y)

    def __truediv__(self, other):
        return Point(self.x / other, self.y / other)

    def __lt__(self, other):
            return self.y < other.y
            return self.x < other.x

    def __eq__(self, other):
        from math import fabs
            return True
            return False

    def norm(self):
        return self.x * self.x + self.y * self.y

    def __abs__(self):
        return sqrt(self.norm())

    def ccw(self, p0, p1):
            
            
        [MASK]

    def project(self, s):
            
            
           
          
        return s.p1 + base * r

    def reflect(self, s):
          
        return self + (proj - self)*2

    def distance(self, s):
            return abs(self - s.p1)
            return abs(self - s.p2)
        return abs(Vector.cross(s.p2-s.p1, self-s.p1) / abs(s.p2-s.p1))


class Vector(Point):
    def __init__(self, x=0.0, y=0.0):
              
              
              
              
              
              

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return Vector(other * self.x, other * self.y)

    def __truediv__(self, other):
        return Vector(self.x / other, self.y / other)

    @classmethod
    def dot(cls, a, b):
        return a.x * b.x + a.y * b.y

    @classmethod
    def cross(cls, a, b):
        return a.x * b.y - a.y * b.x

    @classmethod
    def is_orthogonal(cls, a, b):
        return abs(Vector.dot(a, b)) < Vector.epsilon

    @classmethod
    def is_parallel(cls, a, b):
        return abs(Vector.cross(a, b)) < Vector.epsilon


class Segment(object):
    def __init__(self, p1=Point(), p2=Point()):
              
              
               
               

    def intersect(self, s):
              
              
        return ans1 <= 0 and ans2 <= 0

    def cross_point(self, s):
            
           
           
              
        return self.p1 + (self.p2 - self.p1) * t

    def distance(self, s):
            return 0.0
          
          
          
          
        return min(d1, d2, d3, d4)


    @classmethod
    def is_orthogonal(cls, s1, s2):
            
            
        return Vector.is_orthogonal(a, b)

    @classmethod
    def is_parallel(cls, s1, s2):
            
            
        return Vector.is_parallel(a, b)


class Line(Segment):
    pass


class Cirle(object):
    def __init__(self, x, y=Point(), r=1.0):
              
              
               
              

    def cross_points(self, s):
              
                    
                    
            return pr + e * base, pr - e * base
              
                
                              
                   
               
               
            return self.c + temp1, self.c + temp2

class Triangle(object):
    def __init__(self, p1, p2, p3):
          
          
          

    def length(self):
           
           
           
        return l1, l2, l3

    def area(self):
            
            
        return sqrt(z * (z-a)*(z-b)*(z-c))

    def is_inside(self, p):
           
           
           
            return True
            return False


def main(args):
      input()
    for _ in range(n):
                    input()
               
           
           
          
          
            print('OK')
            print('NG')


    main(sys.argv[1:])