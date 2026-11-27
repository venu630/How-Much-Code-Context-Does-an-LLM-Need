"""
NTC here
"""
 
 
#!/usr/bin/env python
import os
import sys
from io import BytesIO, IOBase

profile = 0
pypy = 1
 
 
def iin(): return int()


def lin(): return list(map(int, .split()))


def main():
    n = iin()
    a1 = [1]*(n+1)
    for i in range(2, n+1):
        if a1[i]==1:
            for j in range(i, n+1, i):
                a1[j] = i
    ans = 1
    dp = {}
    for i in range(2, n+1):
        x = i
        ch = {}
        [MASK]
        # print(i, ch)
        dp[i] = ch
        ch1 = 1
        for j in ch.values():
            ch1 *= (j+1)
        
        ans += ch1*i
    
        










    




                

        

 
 
 
 
 
 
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
            b = 
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), , self.buffer.seek(ptr)
        self.newlines = 0
        return 
 
    def readline(self):
        while self.newlines == 0:
            b = 
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), , self.buffer.seek(ptr)
        self.newlines -= 1
        return 
 
    def flush(self):
        if self.writable:
            
            self.buffer.truncate(0), self.buffer.seek(0)
 
 
class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: 
        self.read = lambda: .decode("ascii")
        self.readline = lambda: .decode("ascii")
 
if pypy:
    sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
    input = lambda: .rstrip("\r\n")
 
# endregion
 
if __name__ == "__main__":
    if profile:
        import cProfile
        cProfile.run('main()')
    else:
        main()