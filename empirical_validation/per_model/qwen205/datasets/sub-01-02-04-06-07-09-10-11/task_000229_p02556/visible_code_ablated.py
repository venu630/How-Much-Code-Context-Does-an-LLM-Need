sys.setrecursionlimit(2*10**5)
def gcd(a, b):
         
         
def pw(a,b,md):
    result=1
    while(b>0):
            result*=a
            result%=md
        a*=a
        a%=md
        b//=2
     
def inpt():
        
class Point:
    def __init__(self, x, y):
        self.x=x
        self.y=y
def Left_index(points):
    minn=0
    for i in range(1, len(points)):
            minn=i
                minn=i
     
def orientation(p, q, r):
    val= (q.y-p.y)* (r.x-q.x)-\
          (q.x-p.x)* (r.y-q.y)
         
         
         
def convexHull(points, n):
        
    l=Left_index(points)
    hull= []
    p=l
    q=0
    [MASK]
    ans=[]
    for each in hull:
        ans.append((points[each].x,points[each].y))
     

for _ in range(n):
    a,b=inpt()
    points.append(Point(a,b))
    
    exit()
for i in range(len(ans)):
    a,b=ans[i]
    for j in range(i+1,len(ans)):
        c,d=ans[j]
        res=max(res,abs(a-c)+abs(b-d))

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
