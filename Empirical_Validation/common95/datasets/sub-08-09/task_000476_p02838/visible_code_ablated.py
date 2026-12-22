def main():
    input()
    input() 
        

  [MASK]
  
  print(ans%mod)




py2 = round(0.5)
if py2:
    from future_builtins import ascii, filter, hex, map, oct, zip
      

import os, sys
from io import IOBase, BytesIO

BUFSIZE = 8192
class FastIO(BytesIO):
      

    def __init__(self, file):
          
          
                
               

    def _fill(self):
          os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
        self.seek((self.tell(), self.seek(0,2), super(FastIO, self).write(s))[0])
        return s

    def read(self):
        while self._fill(): pass
        return super(FastIO,self).read()

    def readline(self):
        while self.newlines == 0:
              ;      
          
        return super(FastIO, self).readline()

    def flush(self):
        if self.writable:
            os.write(self._fd, self.getvalue())
            self.truncate(0), self.seek(0)

class IOWrapper(IOBase):
    def __init__(self, file):
          
          
          
        if py2:
              
              
              
        else:
               self.buffer.write(s.encode('ascii'))
              self.buffer.read()
              self.buffer.readline()


sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip('\r\n')

import sys
class ostream:
    def __lshift__(self,a):
        sys.stdout.write(str(a))
        return self
cout = ostream()
endl = '\n'

def readnumbers(zero = 0):
           
      ;   ;   ;   ;   sys.stdin.buffer.read()
    try:
        while True:
            if s[i] >= b'0' [0]:
                        
            elif s[i] == b'-' [0]:   
            elif s[i] != b'\r' [0]:
                A.append()
                  ;   
              
    except:pass
    if s and s[-1] >= b'0' [0]:
        A.append()
    return A

if __name__== "__main__":
  main()