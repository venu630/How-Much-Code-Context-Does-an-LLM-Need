"""
// Author : snape_here - Susanta Mukherjee
     
"""
 
from __future__ import division, print_function
 
import os,sys
from io import BytesIO, IOBase
 
if sys.version_info[0] < 3:
    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip
 
 
def ii(): return int(input())
def si(): return input()
def mi(): return map(int,input().split())
def li(): return list(mi())
 
 
def gcd(x, y):
    while y:
        x, y = y, x % y
    return x
    
 
def read():
    sys.stdin = open('input.txt', 'r')  
    sys.stdout = open('output.txt', 'w') 
 
 
import math

mod=1000000007 

def main():

    a,b=mi()
    x=int(math.ceil(a/(0.08)))
    y=int(math.ceil(b/(0.1)))
    #print(x,y)
    total_correct = a + b
    # We need total_correct / (x + y + z) >= 0.25, where z is the number of questions in third test
    # But note: a and b are percentages, so actual correct answers are (a/100)*x and (b/100)*y
    # However, the problem states "two integers representing the percentage of correct answers"
    # This means a% of questions in test1, b% in test2
    # Let n1 = x, n2 = y, n3 = z (unknown)
    # Then: (a*x/100 + b*y/100 + c*z/100) / (x + y + z) >= 0.25
    # => a*x + b*y + c*z >= 25*(x + y + z)
    # => c*z >= 25*(x + y + z) - a*x - b*y
    # But we want minimum z such that there exists c (0<=c<=100) satisfying this
    # Rearranging: c*z >= 25*x + 25*y + 25*z - a*x - b*y
    # => c*z - 25*z >= 25*x + 25*y - a*x - b*y
    # => z*(c - 25) >= x*(25 - a) + y*(25 - b)
    
    # Since c <= 100, the maximum left side is z*(100-25) = 75*z
    # So we need: 75*z >= x*(25 - a) + y*(25 - b)
    # But wait - the problem says "minimum number of questions that must be answered correctly in a third test"
    # This is ambiguous. Re-reading: "minimum number of questions that must be answered correctly"
    # So it's asking for minimum correct answers in test3, not minimum number of questions in test3.
    
    # Let's reinterpret: 
    # Let p1 = a%, p2 = b%, and we want combined average >= 25%
    # If test1 has n1 questions, test2 has n2 questions, test3 has n3 questions,
    # then correct answers: (a*n1/100), (b*n2/100), and let x be correct in test3.
    # We want: (a*n1/100 + b*n2/100 + x) / (n1 + n2 + n3) >= 0.25
    
    # But we don't know n1, n2, n3. The problem must assume minimal test sizes.
    # Looking at the code: x = ceil(a/0.08) = ceil(a*12.5), y = ceil(b/0.1) = ceil(b*10)
    # This suggests: for test1, minimum n1 such that a% is achievable is n1 = 100/gcd(a,100) but simplified...
    # Actually, to represent percentage a exactly, minimum questions is 100/gcd(a,100)
    # But here: x = ceil(a/0.08) = ceil(12.5*a). Note 0.08 = 8/100 = 2/25, so 1/0.08 = 12.5
    # Similarly, 0.1 = 1/10, so 1/0.1 = 10.
    
    # Alternative interpretation: 
    # The problem likely assumes each test has minimum possible questions to achieve the given percentage.
    # For percentage p, minimum questions is the smallest n such that there exists integer k with k/n = p/100.
    # That is n = 100 / gcd(p,100). But the code uses ceil(p/0.08) = ceil(12.5*p) and ceil(p/0.1)=ceil(10*p).
    # Let's check: if p=8, then ceil(8/0.08)=ceil(100)=100, but min questions for 8% is 25 (2/25=8%).
    # So that doesn't match.
    
    # Another possibility: the problem is about achieving 25% overall, and the given percentages are exact.
    # Let the first test have n1 questions with a% correct => correct1 = a*n1/100, so n1 must be multiple of 100/gcd(a,

# region fastio#
 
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
 
 
def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
    sep, file = kwargs.pop("sep", " "), kwargs.pop("file", sys.stdout)
    at_start = True
    for x in args:
        if not at_start:
            file.write(sep)
        file.write(str(x))
        at_start = False
    file.write(kwargs.pop("end", "\n"))
    if kwargs.pop("flush", False):
        file.flush()
 
 
if sys.version_info[0] < 3:
    sys.stdin, sys.stdout = FastIO(sys.stdin), FastIO(sys.stdout)
else:
    sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
 
input = lambda: sys.stdin.readline().rstrip("\r\n")
 
# endregion
 
 
if __name__ == "__main__":
    #read()
    main() 
#Comment read()
