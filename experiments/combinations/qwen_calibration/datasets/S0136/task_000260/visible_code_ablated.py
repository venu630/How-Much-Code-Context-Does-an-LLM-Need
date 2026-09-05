#!/usr/bin/env python
"""<https://github.com/cheran-senthil/PyRival>"""
from __future__ import division, print_function

import os
import sys
from io import BytesIO, IOBase

    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip
      
              


def main():
      read()
      
      
      
    for ch in s:
                  
              
              
        [MASK]
    print(ans)


def slow(s):
      
    while True:
          
              
               
            break
    return ans

# region fastio

BUFSIZE = 8192


class FastIO(IOBase):
      

    def __init__(self, file):
          
          
                 
              

    def read(self):
            return self.buffer.read()
        return os.read(self._fd, os.fstat(self._fd).st_size)

    def readline(self):
        while self.newlines == 0:
              os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
                 
              
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
          
        return self.buffer.readline()

    def flush(self):
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)


def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
           
      
    for x in args:
            file.write(sep)
        file.write(str(x))
          
    file.write(kwargs.pop("end", b"\n"))
        file.flush()


sys.stdin, sys.stdout = FastIO(sys.stdin), FastIO(sys.stdout)
input = lambda: sys.stdin.readline().rstrip(b"\r\n")


def read():
    return input()


def read_array(sep=None, maxsplit=-1):
    return read().split(sep, maxsplit)


def read_int():
    return int(read())


def read_int_array(sep=None, maxsplit=-1):
    return [int(a) for a in read_array(sep, maxsplit)]

# endregion

    main()