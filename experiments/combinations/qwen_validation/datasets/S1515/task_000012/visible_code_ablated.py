"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0143

"""


class Point(object):
    

    def __init__(self, x=0.0, y=0.0):
            
            
            
            

    def __add__(self, other):
         

    def __sub__(self, other):
         

    def __mul__(self, other):
         

    def __truediv__(self, other):
         

    def __lt__(self, other):
             
             

    def __eq__(self, other):
             
             

    def norm(self):
         

    def __abs__(self):
         

    def ccw(self, p0, p1):
        
        
        [MASK]

    def project(self, s):
        
        
        
        
         

    def reflect(self, s):
        
          

    def distance(self, s):
             
             
         


class Vector(Point):
    def __init__(self, x=0.0, y=0.0):
            
            
            
            
            
            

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
            
            
            
            

    def intersect(self, s):
        
        
          

    def cross_point(self, s):
        
        
        
         
          

    def distance(self, s):
             
        
        
        
        
         


    @classmethod
    def is_orthogonal(cls, s1, s2):
        
        
         

    @classmethod
    def is_parallel(cls, s1, s2):
        
        
         


class Line(Segment):
    pass


class Cirle(object):
    def __init__(self, x, y=Point(), r=1.0):
            
            
            
            

    def cross_points(self, s):
            
             
             
             
            
            
             
            
            
            
             

class Triangle(object):
    def __init__(self, p1, p2, p3):
        
        
        

    def length(self):
        
        
        
         

    def area(self):
        
         
          

    def is_inside(self, p):
        
        
        
             
             


def main(args):
    
    for _ in range(n):
        
        
        
        
        
        
            
            


    main(sys.argv[1:])