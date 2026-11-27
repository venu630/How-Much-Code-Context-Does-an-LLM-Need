import os
import sys
from io import BytesIO, IOBase
def gcd(a, b) : 
    if (a == 0) : 
        return b 
          
    return gcd(b % a, a)

def modInverse(a, m) : 
    g = gcd(a, m) 
    if (g != 1) : 
        return -1 
    else : 
        return power(a, m-2, m)
      
# To compute x^y under modulo m 
def power(x, y, m) : 
    if (y == 0) : 
        return 1
          
    p = power(x, y // 2, m) % m 
    p = (p * p) % m 
  
    if(y % 2 == 0) : 
        return p  
    else :  
        return ((x * p) % m) 

MOD = 10**9 + 7
def main():
    t = 1
    data = sys.stdin.read().split()
    n = int(data[0])
    k = int(data[1])
    A = list(map(int, data[2:2+n]))
    
    # The grade for term i (for i>=k) is the product of A[i-k] ... A[i-1]
    # We need to compare grade[i] and grade[i-1] for i from k+1 to n.
    # grade[i] = A[i-k] * ... * A[i-1]
    # grade[i-1] = A[i-k-1] * ... * A[i-2]
    # grade[i] / grade[i-1] = A[i-1] / A[i-k-1]
    # So, grade[i] > grade[i-1] if and only if A[i-1] > A[i-k-1]
    
    # We can iterate from i = k+1 to n (0-indexed, this corresponds to comparing
    # the grade for term i+1 with the grade for term i)
    # For i in [k, n-1], we compare A[i] with A[i-k]
    
    # The output should be in N-K lines.
    # The i-th line (0-indexed) corresponds to the comparison for term (K+i+1)
    # vs term (K+i). This is the comparison for index i+k vs i.
    
    for i in range(k, n):
        if A[i] > A[i - k]:
            print("Yes")
        else:
            print("No")



        




































# region fastio
BUFSIZE = 8192
class FastIO(IOBase):
    newlines = 0
    def __init__(self, file):
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None
 
    def read(self):
        while True:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines = 0
        return self.buffer.read()
 
    def readline(self):
        while self.newlines == 0:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()
 
    def flush(self):
        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)

class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")
sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")
# endregion
 
if __name__ == "__main__":
    main()
