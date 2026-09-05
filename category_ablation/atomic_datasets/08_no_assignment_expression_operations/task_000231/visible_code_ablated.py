#!/usr/bin/env python
from __future__ import division, print_function

import os
import sys
import decimal
from io import BytesIO, IOBase

if sys.version_info[0] < 3:
    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip


def main():
      input()

       
       
       
       
       
       
       
       

    for _ in range(n):
            input()

        if y <= 0:
              
              
        if y >= 0:
              
              

        [MASK]
        if x >= 0:
              
              

            if y >= 0:
                  
                  
            if y <= 0:
                  
                  

              

    print(max(dist(tl), dist(tr), dist(bl), dist(br), dist(t), dist(b), dist(l), dist(r)))


# region fastio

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


def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
           
      
    for x in args:
        if not at_start:
            file.write(sep)
        file.write(str(x))
          
    file.write(kwargs.pop("end", "\n"))
    if kwargs.pop("flush", False):
        file.flush()


if sys.version_info[0] < 3:
        
else:
        

input = lambda: sys.stdin.readline().rstrip("\r\n")

# endregion

if __name__ == "__main__":
    main()