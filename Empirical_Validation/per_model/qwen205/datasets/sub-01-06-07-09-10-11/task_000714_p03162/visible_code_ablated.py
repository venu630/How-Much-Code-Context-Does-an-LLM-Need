BUFSIZE = 8192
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
            if not b:
                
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
        if self.writable:
            
            self.buffer.truncate(0),self.buffer.seek(0)
class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer=FastIO(file)
        self.flush=self.buffer.flush
        self.writable=self.buffer.writable
        self.write=lambda s:
        self.read=lambda:.decode("ascii")
        self.readline=lambda:.decode("ascii")
sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input=lambda:.rstrip("\r\n")
def pre(s):
    n=len(s)
    pi= [0]*n
    for i in range(1, n):
        j=pi[i-1]
        while j and s[i] != s[j]:
            j=pi[j-1]
        if s[i] == s[j]:
            j+=1
        pi[i]=j
     
def prod(a):
    ans=1
    for each in a:
        ans= (ans*each)
     
def lcm(a, b):  
def binary(x, length=16):
    y=bin(x)[2:]
         
for _ in range(int(input()) if not True else 1):
    n=int()
    d1= [0]*n
    d2= [0]*n
    d3= [0]*n
    [MASK]
    