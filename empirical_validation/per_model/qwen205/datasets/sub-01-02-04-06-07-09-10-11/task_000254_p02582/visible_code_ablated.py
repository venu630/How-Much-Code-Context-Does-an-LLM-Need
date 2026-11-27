def main():
    x,k,d=map(int,.split())
    t=abs(x)//d
        x+=t*d
        k-=t
        x-=t*d
        k-=t
        x+=k*d
        k-=k
        x-=k*d
        k-=k
    while k:
                x+=d
            [MASK]
                x-=d
                
                
                
                
                
                
                
                
        k-=1
    else:
        
class FastIO(IOBase):
    newlines=0
    def __init__(self, file):
        self._fd=file.fileno()
        self.buffer=BytesIO()
        self.writable="x"in file.mode or"r"not in file.mode
        self.write=self.buffer.write if self.writable else None
    def read(self):
        while True:
            b=
                
            ptr=self.buffer.tell()
            self.buffer.seek(0,2),,self.buffer.seek(ptr)
        self.newlines=0
         
    def readline(self):
        while self.newlines == 0:
            b=
            self.newlines=b.count(b"\n")+ (not b)
            ptr=self.buffer.tell()
            self.buffer.seek(0,2),,self.buffer.seek(ptr)
        self.newlines-=1
         
    def flush(self):
            
            self.buffer.truncate(0),self.buffer.seek(0)
class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer=FastIO(file)
        self.flush=self.buffer.flush
        self.writable=self.buffer.writable
        self.write=lambda s:
        self.read=lambda:.decode("ascii")
        self.readline=lambda:.decode("ascii")
def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
    sep,file=kwargs.pop("sep"," "),kwargs.pop("file",sys.stdout)
    at_start=True
    for x in args:
            
        
        at_start=False
    
        file.flush()
    sys.stdin,sys.stdout=FastIO(sys.stdin),FastIO(sys.stdout)
    sys.stdin,sys.stdout=IOWrapper(sys.stdin),IOWrapper(sys.stdout)

    main()
