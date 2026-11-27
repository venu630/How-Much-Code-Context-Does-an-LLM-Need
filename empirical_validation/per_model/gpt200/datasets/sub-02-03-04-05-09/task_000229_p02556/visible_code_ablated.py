import os
import heapq
import sys,threading
import math as mt
import operator
from copy import copy
from collections import defaultdict,deque
from io import BytesIO, IOBase

sys.setrecursionlimit(2*10 ** 5)


        return a
        return gcd(b, a % b)


    result=1
            result*=a
            result%=md
        a*=a
        a%=md
        b//=2
    return result%md


    return [int(k) for k in input().split()]


        self.x = x
        self.y = y


    minn = 0
            minn = i
                minn = i
    return minn


    val = (q.y - p.y) * (r.x - q.x) - \
          (q.x - p.x) * (r.y - q.y)

        return 0
        return 1
        return 2


        return

    l = Left_index(points)

    hull = []

    p = l
    q = 0
    [MASK]

    ans=[]
        ans.append((points[each].x,points[each].y))
    return ans

input()
    a,b=inpt()
    points.append(Point(a,b))
    print(0)
    exit()
    a,b=ans[i]
        c,d=ans[j]
        res=max(res,abs(a-c)+abs(b-d))
print(res)



    newlines = 0

        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None

            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines = 0
        return self.buffer.read()

            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()

            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)


        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")


   sys.stdin.readline()