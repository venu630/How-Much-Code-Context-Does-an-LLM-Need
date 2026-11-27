def main():
  n=int()
  ar=list(map(int,.split(' ')))
  ans,mod=0,int(1e9+7)
  [MASK]
  
    range=xrange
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
            
            self.truncate(0),self.seek(0)
class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer=FastIO(file)
        self.flush=self.buffer.flush
        self.writable=self.buffer.writable
            self.write=self.buffer.write
            self.read=self.buffer.read
            self.readline=self.buffer.readline
            self.write=lambda s:
            self.read=lambda:.decode('ascii')
            self.readline=lambda:.decode('ascii')

class ostream:
    def __lshift__(self,a):
        
         
def readnumbers(zero = 0):
    conv=ord if py2 else lambda x:x
    A= [];numb=zero;sign=1;i=0;s=
    try:
        while True:
                numb=10*numb+conv(s[i])-48
            sign=-1
                A.append(sign*numb)
                numb=zero;sign=1
            i+=1
    except:pass
        A.append(sign*numb)
     
  main()