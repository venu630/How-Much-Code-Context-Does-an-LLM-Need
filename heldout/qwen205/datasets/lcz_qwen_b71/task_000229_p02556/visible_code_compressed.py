import os
import heapq
import sys,threading
import math as mt
import operator
from copy import copy
from collections import defaultdict,deque
from io import BytesIO, IOBase

sys.setrecursionlimit(2*10 ** 5)
#threading.stack_size(2**27)




def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)




def pw(a,b,md):
    result=1
    while(b>0):
        if(b%2==1):
            result*=a
            result%=md
        a*=a
        a%=md
        b//=2
    return result%md




def inpt():
    return [int(k) for k in input().split()]

# ... 





 

def convexHull(points, n):

    # There must be at least 3 points
    if n < 3:
        return
 

    # Find the leftmost point
    l = Left_index(points)
 

    hull = []
 

    p = l
    q = 0
    [MASK]

 
    # Print Result
    ans=[]
    for each in hull:
        ans.append((points[each].x,points[each].y))
    return ans
 
n=int(input())
points = []
for _ in range(n):
    a,b=inpt()

    # ... 








    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")


sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")