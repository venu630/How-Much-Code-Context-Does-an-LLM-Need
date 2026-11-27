import os
import heapq
import sys,threading
import math as mt
import operator
from copy import copy
from collections import defaultdict,deque
from io import BytesIO, IOBase

sys.setrecursionlimit(  )
#threading.stack_size(2**27)


def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)


def pw(a,b,md):
    
    while(b>0):
        if(b%2==1):
            
            
        
        
        
    return result%md


def inpt():
    return [int(k) for k in input().split()]


class Point:
    def __init__(self, x, y):
          
          


def Left_index(points):
      
    for i in range(1, len(points)):
        if points[i].x < points[minn].x:
              
        elif points[i].x == points[minn].x:
            if points[i].y > points[minn].y:
                  
    return minn


def orientation(p, q, r):
              
                

    if val == 0:
        return 0
    elif val > 0:
        return 1
    else:
        return 2


def convexHull(points, n):
    # There must be at least 3 points
    if n < 3:
        return

    # Find the leftmost point
      

      

      
      
    [MASK]

    # Print Result
    
    for each in hull:
        ans.append((points[each].x,points[each].y))
    return ans

n=int(input())
points = []
for _ in range(n):
    
    points.append(Point(a,b))
ans=convexHull(points, len(points))
#print(ans)
res=0
if(not ans):
    print(0)
    exit()
for i in range(len(ans)):
    
    for j in range(i+1,len(ans)):
        
        
print(res)


BUFSIZE = 8192

class FastIO(IOBase):
      

    def __init__(self, file):
          
          
                 
              

    def read(self):
        while True:
              os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            if not b:
                break
              
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
          
        return self.buffer.read()

    def readline(self):
        while self.newlines == 0:
              os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
                 
              
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
          
        return self.buffer.readline()

    def flush(self):
        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)


class IOWrapper(IOBase):
    def __init__(self, file):
          
          
          
            self.buffer.write(s.encode("ascii"))
           self.buffer.read()
           self.buffer.readline()


sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")