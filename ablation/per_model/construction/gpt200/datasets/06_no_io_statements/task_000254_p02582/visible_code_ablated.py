import os
import sys
from io import BytesIO, IOBase


def main():
    x,k,d = map(int,.split())
    
    t = abs(x)//d
    
    if t<=k and x<0:
        x+=t*d
        k-=t
    elif t<=k and x>0:
        x-=t*d
        k-=t
    elif t>k and x<0:
        x+=k*d
        k-=k
    elif t>k and x>0:
        x-=k*d
        k-=k
    
    while k:
        if x<0:
            if x+d<0:
                x+=d
            [MASK]
        else:
            if x-d>0:
                x-=d
            elif abs(x-d)<=abs(x) and (k-1)%2 == 0:
                
                break
            elif abs(x-d)<=abs(x) and (k-1)%2 != 0:
                
                break
            elif abs(x-d)>=abs(x) and (k)%2 == 0:
                
                break
            elif abs(x-d)>=abs(x) and (k)%2 != 0:
                
                break
        k-=1
    else:
        
            
        
    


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



import collections
if __name__=='__main__':
    main()
##    
##