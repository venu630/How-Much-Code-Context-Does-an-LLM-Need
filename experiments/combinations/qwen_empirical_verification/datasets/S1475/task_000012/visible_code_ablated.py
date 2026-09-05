"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0143

"""


class Point(object):
    

    def __init__(self, x=0.0, y=0.0):
        if isinstance(x, tuple):
            
            
        else:
            
            

    def __add__(self, other):
         

    def __sub__(self, other):
         

    def __mul__(self, other):
         

    def __truediv__(self, other):
         

    def __lt__(self, other):
        if self.x == other.x:
             
        else:
             

    def __eq__(self, other):
        if fabs(self.x - other.x) < Point.epsilon and fabs(self.y - other.y) < Point.epsilon:
             
        else:
             

    def norm(self):
         

    def __abs__(self):
         

    def ccw(self, p0, p1):
        
        
        [MASK]

    def project(self, s):
        
        
        
        
         

    def reflect(self, s):
        
          

    def distance(self, s):
        if Vector.dot(s.p2-s.p1, self-s.p1) < 0.0:
             
        if Vector.dot(s.p1-s.p2, self-s.p2) < 0.0:
             
         


class Vector(Point):
    def __init__(self, x=0.0, y=0.0):
        if isinstance(x, tuple):
            
            
        elif isinstance(x, Point):
            
            
        else:
            
            

    def __add__(self, other):
         

    def __sub__(self, other):
         

    def __mul__(self, other):
         

    def __truediv__(self, other):
         

    @classmethod
    def dot(cls, a, b):
         

    @classmethod
    def cross(cls, a, b):
         

    @classmethod
    def is_orthogonal(cls, a, b):
         

    @classmethod
    def is_parallel(cls, a, b):
         


class Segment(object):
    def __init__(self, p1=Point(), p2=Point()):
        if isinstance(p1, Point):
            
            
        elif isinstance(p1, tuple):
            
            

    def intersect(self, s):
        
        
          

    def cross_point(self, s):
        
        
        
         
          

    def distance(self, s):
        if self.intersect(s):
             
        
        
        
        
         


    @classmethod
    def is_orthogonal(cls, s1, s2):
        
        
         

    @classmethod
    def is_parallel(cls, s1, s2):
        
        
         


class Line(Segment):
    pass


class Cirle(object):
    def __init__(self, x, y=Point(), r=1.0):
        if isinstance(x, Point):
            
            
        elif isinstance(x, tuple):
            
            

    def cross_points(self, s):
        if isinstance(s, Segment):
            
             
             
             
        elif isinstance(s, Cirle):
            
            
             
            
            
            
             

class Triangle(object):
    def __init__(self, p1, p2, p3):
        
        
        

    def length(self):
        
        
        
         

    def area(self):
        
         
          

    def is_inside(self, p):
        
        
        
        if (t1 < 0 and t2 < 0 and t3 < 0) or t1 > 0 and t2 > 0 and t3 > 0:
             
        else:
             


def main(args):
    input()
    for _ in range(n):
        input()
        
        
        
        
        
        if result_k != result_s:
            print('OK')
        else:
            print('NG')


if __name__ == '__main__':
    main(sys.argv[1:])