"""                         
Beautiful is better than ugly.
    Explicit is better than implicit.
Simple is better than complex.
    Complex is better than complicated.
Flat is better than nested.
    Sparse is better than dense.
    * Readability counts *
 // Author : raj1307 - Raj Singh
 // Date   : 19.05.19
"""
if sys.version_info[0] < 3:
    pass
else:
    _str=str
    str=lambda x=b"":x if type(x)is bytes else _str(x).encode()
def ii():  
def si():  
def mi():   
def li():  
def dmain():
    sys.setrecursionlimit(100000000)
    threading.stack_size(40960000)
    thread=threading.Thread(target=main)
    thread.start()
abc='abcdefghijklmnopqrstuvwxyz'
abd={'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6, 'h': 7, 'i': 8, 'j': 9, 'k': 10, 'l': 11, 'm': 12, 'n': 13, 'o': 14, 'p': 15, 'q': 16, 'r': 17, 's': 18, 't': 19, 'u': 20, 'v': 21, 'w': 22, 'x': 23, 'y': 24, 'z': 25}
mod,MOD=1000000007,998244353
vow=['a','e','i','o','u']
dx,dy=[-1,1,0,0],[0,0,1,-1]
def getKey(item):  
def sort2(l): 
def d2(n,m,num):        
def isPowerOfTwo (x):     
def decimalToBinary(n):  
def ntl(n):    
def powerMod(x,y,p):
    res=1
    x%=p
    while y > 0:
        if y&1:
            res= (res*x)%p
        y=y>>1
        x= (x*x)%p1
     
def gcd(x, y):
    while y:
        x,y=y,x%y
     
def isPrime(n) : 
    if (n <= 1) :  
    if (n <= 3) :  
    if (n % 2 == 0 or n % 3 == 0) :  
    i=5
    while(i * i <= n) : 
        if (n % i == 0 or n % (i + 2) == 0) : 
             
        i=i+6
     
def main():
    s=si()
    a=s[0]+s[1]
    a=int(a)
    b=s[2]+s[3]
    b=int(b)
    [MASK]
BUFSIZE = 8192
class FastIO(IOBase):
    newlines=0
    def __init__(self, file):
        self._fd=file.fileno()
        self.buffer=BytesIO()
        self.writable="x"in file.mode or"r"not in file.mode
        self.write=self.buffer.write if self.writable else None
    def read(self):
        if self.buffer.tell():
             
         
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
def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
    sep,file=kwargs.pop("sep",b" "),kwargs.pop("file",sys.stdout)
    at_start=True
    for x in args:
        if not at_start:
            
        
        at_start=False
    
    if kwargs.pop("flush", False):
        file.flush()
sys.stdin, sys.stdout = FastIO(sys.stdin), FastIO(sys.stdout)
input=lambda:.rstrip(b"\r\n")
if __name__ == "__main__":
    main()
