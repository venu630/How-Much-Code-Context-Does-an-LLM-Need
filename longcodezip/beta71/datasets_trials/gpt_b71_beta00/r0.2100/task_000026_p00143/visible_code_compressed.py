# -*- coding: utf-8 -*-
"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0143

"""
import sys
from sys import stdin
input = stdin.readline
from math import sqrt, atan2, acos, sin, cos




class Point(object):
    epsilon = 1e-10

# ... 







    def __lt__(self, other):
        if self.x == other.x:
            return self.y < other.y
        else:
            return self.x < other.x



    def __eq__(self, other):
        from math import fabs
        if fabs(self.x - other.x) < Point.epsilon and fabs(self.y - other.y) < Point.epsilon:
            return True
        else:
            return False

# ... 




    def ccw(self, p0, p1):
        # ??????2???(p0, p1)?????????????????????????????????????????¢????????????
        a = Vector(p1 - p0)
        b = Vector(self - p0)
        [MASK]

# ... 

















    def intersect(self, s):
        # ????????¨??????????????????????????????????????????????????????
        ans1 = s.p1.ccw(self.p1, self.p2) * s.p2.ccw(self.p1, self.p2)
        ans2 = self.p1.ccw(s.p1, s.p2) * self.p2.ccw(s.p1, s.p2)
        return ans1 <= 0 and ans2 <= 0

# ... 














    def is_inside(self, p):
        # ???p?????????????§???¢????????´?????????????????????
        t1 = p.ccw(self.p1, self.p2)
        t2 = p.ccw(self.p2, self.p3)
        t3 = p.ccw(self.p3, self.p1)
        if (t1 < 0 and t2 < 0 and t3 < 0) or t1 > 0 and t2 > 0 and t3 > 0:
            return True
        else:
            return False




def main(args):
    n = int(input())
    for _ in range(n):
        xp1, yp1, xp2, yp2, xp3, yp3, xk, yk, xs, ys = map(int, input().split())
        t = Triangle(Point(xp1, yp1), Point(xp2, yp2), Point(xp3, yp3))
        pk = Point(xk, yk)
        ps = Point(xs, ys)
        result_k = t.is_inside(pk)
        result_s = t.is_inside(ps)
        if result_k != result_s:
            print('OK')
        else:
            print('NG')


if __name__ == '__main__':
    main(sys.argv[1:])