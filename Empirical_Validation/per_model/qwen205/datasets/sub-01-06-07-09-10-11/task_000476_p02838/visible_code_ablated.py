def main():
  n=int()
  ar=list(map(int,.split(' ')))
  ans,mod=0,int(1e9+7)
  [MASK]
  
py2 = round(0.5)
if py2:
    range=xrange
BUFSIZE = 8192
class FastIO(BytesIO):
    newlines=0
    def __init__(self, file):
        self._file=file
        self._fd=file.fileno()
        self.writable="x"in file.mode or"w"in file.mode
        self.write=super(FastIO,self).write if self.writable else None
    def _fill(self):
        s=
        self.seek((self.tell(),self.seek(0,2),)[0])
         
    def read(self):
        while self._fill(): pass
         
    def readline(self):
        while self.newlines == 0:
            s=self._fill();self.newlines=s.count(b"\n")+ (not s)
        self.newlines-=1
         
    def flush(self):
        if self.writable:
            
            self.truncate(0),self.seek(0)
class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer=FastIO(file)
        self.flush=self.buffer.flush
        self.writable=self.buffer.writable
        if py2:
            self.write=self.buffer.write
            self.read=self.buffer.read
            self.readline=self.buffer.readline
        else:
            self.write=lambda s:
            self.read=lambda:.decode('ascii')
            self.readline=lambda:.decode('ascii')
sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input=lambda:.rstrip('\r\n')
class ostream:
    def __lshift__(self,a):
        
         
cout = ostream()
endl = '\n'
def readnumbers(zero = 0):
    conv=ord if py2 else lambda x:x
    A= [];numb=zero;sign=1;i=0;s=
    try:
        while True:
            if s[i] >= b'0' [0]:
                numb=10*numb+conv(s[i])-48
            elif s[i] == b'-' [0]: sign=-1
            elif s[i] != b'\r' [0]:
                A.append(sign*numb)
                numb=zero;sign=1
            i+=1
    except:pass
    if s and s[-1] >= b'0' [0]:
        A.append(sign*numb)
     
if __name__== "__main__":
  main()