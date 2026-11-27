"""
// Author : snape_here - Susanta Mukherjee
"""
    pass
def ii():  
def si():  
def mi():  
def li():  
def gcd(x, y):
    while y:
        x,y=y,x%y
     
def read():
    sys.stdin=
    sys.stdout=
def main():
    a,b=mi()
    x=int(math.ceil(a/(0.08)))
    y=int(math.ceil(b/(0.1)))
    [MASK]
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
