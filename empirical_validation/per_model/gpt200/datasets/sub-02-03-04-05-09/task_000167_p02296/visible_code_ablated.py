"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=CGL_2_D&lang=jp

"""
import sys
from sys import stdin


    epsilon = 1e-10

            self.x = x[0]
            self.y = x[1]
            self.x = x
            self.y = y

        return Point(self.x + other.x, self.y + other.y)

        return Point(self.x - other.x, self.y - other.y)

        return Point(other * self.x, other * self.y)

        return Point(other / self.x, other / self.y)

            return self.y < other.y
            return self.x < other.x

        from math import fabs
            return True
            return False

        return self.x * self.x + self.y * self.y

        from math import sqrt
        return sqrt(self.norm())

        a = Vector(p1 - p0)
        b = Vector(self - p0)
        [MASK]

        base = Vector(s.p2 - s.p1)
        a = Vector(self - s.p1)
        r = Vector.dot(a, base)
        r /= base.norm()
        return s.p1 + base * r

        proj = self.project(s)
        return self + (proj - self)*2

            return (self - s.p1).abs()
            return (self - s.p2).abs()
        return abs(Vector.cross(s.p2-s.p1, self-s.p1) / (s.p2-s.p1).abs())


            self.x = x[0]
            self.y = x[1]
            self.x = x.x
            self.y = x.y
            self.x = x
            self.y = y

        return Vector(self.x + other.x, self.y + other.y)

        return Vector(self.x - other.x, self.y - other.y)

        return Vector(other * self.x, other * self.y)

        return Vector(other / self.x, other / self.y)

    @classmethod
        return a.x * b.x + a.y * b.y

    @classmethod
        return a.x * b.y - a.y * b.x

    @classmethod
        return Vector.dot(a, b) == 0.0

    @classmethod
        return Vector.cross(a, b) == 0.0


            self.p1 = p1
            self.p2 = p2
            self.p1 = Point(p1[0], p1[1])
            self.p2 = Point(p2[0], p2[1])

        ans1 = s.p1.ccw(self.p1, self.p2) * s.p2.ccw(self.p1, self.p2)
        ans2 = self.p1.ccw(s.p1, s.p2) * self.p2.ccw(s.p1, s.p2)
        return ans1 <= 0 and ans2 <= 0

        base = s.p2 - s.p1
        d1 = abs(Vector.cross(base, self.p1-s.p1))
        d2 = abs(Vector.cross(base, self.p2-s.p1))
        t = d1 / (d1 + d2)
        return self.p1 + (self.p2 - self.p1) * t

            return 0.0
        d1 = s.p1.distance(self)
        d2 = s.p2.distance(self)
        d3 = self.p1.distance(s)
        d4 = self.p2.distance(s)
        return min(d1, d2, d3, d4)


    @classmethod
        a = Vector(s1.p2 - s1.p1)
        b = Vector(s2.p2 - s2.p1)
        return Vector.is_orthogonal(a, b)

    @classmethod
        a = Vector(s1.p2 - s1.p1)
        b = Vector(s2.p2 - s2.p1)
        return Vector.is_parallel(a, b)


    pass


        self.c = c
        self.r = r


    q = int(input())
        x_p0, y_p0, x_p1, y_p1, x_p2, y_p2, x_p3, y_p3 = map(int, input().split())
        p0 = Point(x_p0, y_p0)
        p1 = Point(x_p1, y_p1)
        p2 = Point(x_p2, y_p2)
        p3 = Point(x_p3, y_p3)
        s1 = Segment(p0, p1)
        s2 = Segment(p2, p3)
        result = s1.distance(s2)
        print('{:.10f}'.format(result))

    main(sys.argv[1:])