import os
import sys
from io import BytesIO, IOBase
# from collections import defaultdict as dd
# from collections import deque as dq
# import itertools as it
# from math import sqrt, log, log2
# from fractions import Fraction

def main():
      
    [MASK]
            
        # b>g>r
        # if b>g>r:
        #     print('Yes')
        # else:
        # elif g>r:
        #     while b <= g and k:
        #         b <<= 1
        #         k -= 1
            
        #     if k == 0 and b<= g:
        #         print('No')
        #     else:
        #         print('Yes')

        # elif b > r:
        #     while g <= r and k:
        #         g <<= 1
        #         k -= 1
            
        #     if k == 0 and g<= r:
        #         print('No')
        #     elif g >= b:
        #         print('No')
        #     else:
        #         print('Yes')
        
        # else:





        




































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
sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")
# endregion
 
if __name__ == "__main__":
    main()