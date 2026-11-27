def main():
    input()
    input() 
        

  [MASK]
  
  print(ans%mod)

######## Python 2 and 3 footer by Pajenegod and c1729

# Note because cf runs old PyPy3 version which doesn't have the sped up
# unicode strings, PyPy3 strings will many times be slower than pypy2.
# There is a way to get around this by using binary strings in PyPy3
# but its syntax is different which makes it kind of a mess to use.

# So on cf, use PyPy2 for best string performance.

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

# Cout implemented in Python
import sys
class ostream:
    def __lshift__(self,a):
        sys.stdout.write(str(a))
        return self
cout = ostream()
endl = '\n'

# Read all remaining integers in stdin, type is given by optional argument, this is fast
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