"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0143

"""
import sys
from sys import stdin
input = stdin.readline
from math import sqrt, atan2, acos, sin, cos


class Point(object):
    epsilon = 1e-10

    def __init__(self, x=0.0, y=0.0):
            self.x = x[0]
            self.y = x[1]
            self.x = x
            self.y = y

    def __add__(self, other):
              

    def __sub__(self, other):
              

    def __mul__(self, other):
              

    def __truediv__(self, other):
              

    def __lt__(self, other):
               
               

    def __eq__(self, other):
        from math import fabs
             
             

    def norm(self):
               

    def __abs__(self):
         

    def ccw(self, p0, p1):
        a = Vector(p1 - p0)
        b = Vector(self - p0)
        [MASK]

    def project(self, s):
        base = Vector(s.p2 - s.p1)
        a = Vector(self - s.p1)
        r = Vector.dot(a, base)
        r /= base.norm()
             

    def reflect(self, s):
        proj = self.project(s)
             

    def distance(self, s):
               
               
            


class Vector(Point):
    def __init__(self, x=0.0, y=0.0):
            self.x = x[0]
            self.y = x[1]
            self.x = x.x
            self.y = x.y
            self.x = x
            self.y = y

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
            self.p1 = p1
            self.p2 = p2
            self.p1 = Point(p1[0], p1[1])
            self.p2 = Point(p2[0], p2[1])

    def intersect(self, s):
        ans1 = s.p1.ccw(self.p1, self.p2) * s.p2.ccw(self.p1, self.p2)
        ans2 = self.p1.ccw(s.p1, s.p2) * self.p2.ccw(s.p1, s.p2)
               

    def cross_point(self, s):
        base = s.p2 - s.p1
        d1 = abs(Vector.cross(base, self.p1-s.p1))
        d2 = abs(Vector.cross(base, self.p2-s.p1))
        t = d1 / (d1 + d2)
               

    def distance(self, s):
             
        d1 = s.p1.distance(self)
        d2 = s.p2.distance(self)
        d3 = self.p1.distance(s)
        d4 = self.p2.distance(s)
            


    @classmethod
    def is_orthogonal(cls, s1, s2):
        a = Vector(s1.p2 - s1.p1)
        b = Vector(s2.p2 - s2.p1)
          

    @classmethod
    def is_parallel(cls, s1, s2):
        a = Vector(s1.p2 - s1.p1)
        b = Vector(s2.p2 - s2.p1)
          


class Line(Segment):
    pass


class Cirle(object):
    def __init__(self, x, y=Point(), r=1.0):
            self.c = x
            self.r = y
            self.c = Point(x[0], x[1])
            self.r = r

    def cross_points(self, s):
            pr = self.c.project(s)
            e = (s.p2 - s.p1) / abs(s.p2 - s.p1)
            base = sqrt(self.r * self.r - (pr - self.c).norm())
                      
            c2 = s
            d = abs(self.c - c2.c)
            a = acos((self.r * self.r + d * d - c2.r * c2.r) / (2 * self.r * d))
            t = atan2(c2.c.y - self.c.y, c2.c.x - self.c.x)
            temp1 = Point(cos(t+a)*self.r, sin(t+a)*self.r)
            temp2 = Point(cos(t-a)*self.r, sin(t-a)*self.r)
                  

class Triangle(object):
    def __init__(self, p1, p2, p3):
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

    def length(self):
        l1 = hypot(self.p1.x-self.p2.x, self.p1.y-self.p2.y)
        l2 = hypot(self.p2.x-self.p3.x, self.p2.y-self.p3.y)
        l3 = hypot(self.p3.x-self.p1.x, self.p3.y-self.p1.y)
           

    def area(self):
        a, b, c = self.length()
        z = (a+b+c) / 2.0
           

    def is_inside(self, p):
        t1 = p.ccw(self.p1, self.p2)
        t2 = p.ccw(self.p2, self.p3)
        t3 = p.ccw(self.p3, self.p1)
             
             


def main(args):
    n = int(input())
    for _ in range(n):
        xp1, yp1, xp2, yp2, xp3, yp3, xk, yk, xs, ys = map(int, input().split())
        t = Triangle(Point(xp1, yp1), Point(xp2, yp2), Point(xp3, yp3))
        pk = Point(xk, yk)
        ps = Point(xs, ys)
        result_k = t.is_inside(pk)
        result_s = t.is_inside(ps)
            print('OK')
            print('NG')


    main(sys.argv[1:])