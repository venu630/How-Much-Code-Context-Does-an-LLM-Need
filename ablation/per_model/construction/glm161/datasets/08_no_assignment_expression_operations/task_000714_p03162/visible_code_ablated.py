# ------------------- fast io --------------------
import os
import sys
from io import BytesIO, IOBase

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

# ------------------- fast io --------------------
from math import gcd, ceil

def pre(s):
      
        
    for i in range(1, n):
            
        while j and s[i] != s[j]:
                
        if s[i] == s[j]:
              
          
    return pi


def prod(a):
      
    for each in a:
            
    return ans

def lcm(a, b): return a * b // gcd(a, b)


def binary(x, length=16):
      
    return y if len(y) >= length else "0" * (length - len(y)) + y


for _ in range(int(input()) if not True else 1):
      input()
    #a, b = map(int, input().split())
    #c, d = map(int, input().split())
      
      
      
    [MASK]

    print(max(d1[-1], d2[-1], d3[-1]))