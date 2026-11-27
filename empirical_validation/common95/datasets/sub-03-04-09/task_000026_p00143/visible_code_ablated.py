"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0143

"""
import sys
from sys import stdin
input = stdin.readline
from math import sqrt, atan2, acos, sin, cos


    epsilon = 1e-10

            self.x = x[0]
            self.y = x[1]
            self.x = x
            self.y = y

        return Point(self.x + other.x, self.y + other.y)

        return Point(self.x - other.x, self.y - other.y)

        return Point(other * self.x, other * self.y)

        return Point(self.x / other, self.y / other)

            return self.y < other.y
            return self.x < other.x

        from math import fabs
            return True
            return False

        return self.x * self.x + self.y * self.y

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

            return abs(self - s.p1)
            return abs(self - s.p2)
        return abs(Vector.cross(s.p2-s.p1, self-s.p1) / abs(s.p2-s.p1))


            self.x = x[0]
            self.y = x[1]
            self.x = x.x
            self.y = x.y
            self.x = x
            self.y = y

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


            self.c = x
            self.r = y
            self.c = Point(x[0], x[1])
            self.r = r

            pr = self.c.project(s)
            e = (s.p2 - s.p1) / abs(s.p2 - s.p1)
            base = sqrt(self.r * self.r - (pr - self.c).norm())
            return pr + e * base, pr - e * base
            c2 = s
            d = abs(self.c - c2.c)
            a = acos((self.r * self.r + d * d - c2.r * c2.r) / (2 * self.r * d))
            t = atan2(c2.c.y - self.c.y, c2.c.x - self.c.x)
            temp1 = Point(cos(t+a)*self.r, sin(t+a)*self.r)
            temp2 = Point(cos(t-a)*self.r, sin(t-a)*self.r)
            return self.c + temp1, self.c + temp2

        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

        l1 = hypot(self.p1.x-self.p2.x, self.p1.y-self.p2.y)
        l2 = hypot(self.p2.x-self.p3.x, self.p2.y-self.p3.y)
        l3 = hypot(self.p3.x-self.p1.x, self.p3.y-self.p1.y)
        return l1, l2, l3

        a, b, c = self.length()
        z = (a+b+c) / 2.0
        return sqrt(z * (z-a)*(z-b)*(z-c))

        t1 = p.ccw(self.p1, self.p2)
        t2 = p.ccw(self.p2, self.p3)
        t3 = p.ccw(self.p3, self.p1)
            return True
            return False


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