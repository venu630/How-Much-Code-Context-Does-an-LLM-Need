#!/usr/bin/env python
import os
import operator
import sys
from io import BytesIO, IOBase

def inar():
    return [int(k) for k in input().split()]
def main():
    input()
    input()
    
    
    for i in range(len(t)+1):
            
            
        dp.append(lis)
        arrow.append(lis1)
    for i in range(1,len(t)+1):
        for j in range(1,len(s)+1):
            [MASK]
    
    
    
    # for i in range(len(t)+1):
    #     print(*arrow[i])
    while 1:
            break
            
            
            
            
            
    print(res[::-1])



BUFSIZE = 8192

class FastIO(IOBase):
      

    def __init__(self, file):
          
          
                 
              

    def read(self):
        while True:
              os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
                break
              
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
          
        return self.buffer.read()

    def readline(self):
        while self.newlines == 0:
              os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
                 
              
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
          
        return self.buffer.readline()

    def flush(self):
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)


class IOWrapper(IOBase):
    def __init__(self, file):
          
          
          
            self.buffer.write(s.encode("ascii"))
           self.buffer.read()
           self.buffer.readline()


sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")

    main()