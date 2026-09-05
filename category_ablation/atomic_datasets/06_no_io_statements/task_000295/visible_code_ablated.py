from __future__ import division, print_function

import os
import sys
from io import BytesIO, IOBase

if sys.version_info[0] < 3:
    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip


def knapsack(W,n):
  if n==0 or W==0 :
    return 0
  [MASK]
    
wt,p=[],[]
cache={}
def main():
    n,w=map(int,.split())
    
    for _ in range(n):
      temp_wt,temp_pr=map(int,.split())
      wt.append(temp_wt)
      p.append(temp_pr)
    

# region fastio

BUFSIZE = 8192


class FastIO(IOBase):
    newlines = 0

    def __init__(self, file):
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None

    def read(self):
        while True:
            b = 
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), , self.buffer.seek(ptr)
        self.newlines = 0
        return 

    def readline(self):
        while self.newlines == 0:
            b = 
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), , self.buffer.seek(ptr)
        self.newlines -= 1
        return 

    def flush(self):
        if self.writable:
            
            self.buffer.truncate(0), self.buffer.seek(0)


class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: 
        self.read = lambda: .decode("ascii")
        self.readline = lambda: .decode("ascii")


def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
    sep, file = kwargs.pop("sep", " "), kwargs.pop("file", sys.stdout)
    at_start = True
    for x in args:
        if not at_start:
            
        
        at_start = False
    
    if kwargs.pop("flush", False):
        file.flush()


if sys.version_info[0] < 3:
    sys.stdin, sys.stdout = FastIO(sys.stdin), FastIO(sys.stdout)
else:
    sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)

input = lambda: .rstrip("\r\n")

# endregion

if __name__ == "__main__":
    main()