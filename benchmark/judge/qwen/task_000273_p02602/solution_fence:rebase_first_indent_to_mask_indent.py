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
    def main():
        t = 1
        input_data = sys.stdin.read().split()
        idx = 0
        N = int(input_data[idx]); idx += 1
        K = int(input_data[idx]); idx += 1
        A = [int(input_data[idx + i]) for i in range(N)]

        # For term i (1-indexed), grade = product of A[i-K] to A[i-1] (0-indexed)
        # We need to compare grade[i] and grade[i-1] for i from K+1 to N (1-indexed)
        # grade[i] = A[i-K] * A[i-K+1] * ... * A[i-1]
        # grade[i-1] = A[i-K-1] * A[i-K] * ... * A[i-2]
        # So grade[i] / grade[i-1] = A[i-1] / A[i-K-1]
        # Therefore, grade[i] > grade[i-1] iff A[i-1] > A[i-K-1] (since all values are positive)

        for i in range(K+1, N+1):  # i is 1-indexed term number
            # grade for term i uses A[i-K-1+1 : i] = A[i-K : i] (0-indexed)
            # grade for term i-1 uses A[i-K-1 : i-1] (0-indexed)
            # So the new element is A[i-1] (0-indexed: index i-1) and the removed element is A[i-K-1] (0-indexed: index i-K-1)
            if A[i-1] > A[i-K-1]:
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
