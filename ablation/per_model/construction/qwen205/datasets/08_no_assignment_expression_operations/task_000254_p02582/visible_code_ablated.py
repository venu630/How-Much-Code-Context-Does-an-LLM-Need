import os
import sys
from io import BytesIO, IOBase


def main():
      input()
    
      
    
    if t<=k and x<0:
        
        
    elif t<=k and x>0:
        
        
    elif t>k and x<0:
        
        
    elif t>k and x>0:
        
        
    
    while k:
        if x<0:
            if x+d<0:
                
            [MASK]
        else:
            if x-d>0:
                
            elif abs(x-d)<=abs(x) and (k-1)%2 == 0:
                print(abs(x-d))
                break
            elif abs(x-d)<=abs(x) and (k-1)%2 != 0:
                print(abs(x))
                break
            elif abs(x-d)>=abs(x) and (k)%2 == 0:
                print(abs(x))
                break
            elif abs(x-d)>=abs(x) and (k)%2 != 0:
                print(abs(x-d))
                break
        
    else:
        print(abs(x))
            
        
    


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



import collections
if __name__=='__main__':
    main()
##    
##