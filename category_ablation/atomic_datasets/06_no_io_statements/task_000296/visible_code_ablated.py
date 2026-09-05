#!/usr/bin/env python
import os
import operator
import sys
from io import BytesIO, IOBase

def inar():
    return [int(k) for k in .split()]
def main():
    s=
    t=
    dp=[]
    arrow=[]
    for i in range(len(t)+1):
        lis=[0 for k in range(len(s)+1)]
        lis1=["" for l in range(len(s)+1)]
        dp.append(lis)
        arrow.append(lis1)
    for i in range(1,len(t)+1):
        for j in range(1,len(s)+1):
            [MASK]
    res=""
    i=len(t)
    j=len(s)
    # for i in range(len(t)+1):
    #     print(*arrow[i])
    while 1:
        if i==0 or j==0:
            break
        if arrow[i][j]=="C":
            res+=s[j-1]
            i-=1
            j-=1
        elif arrow[i][j]=="U":
            i-=1
        else:
            j-=1
    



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


sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: .rstrip("\r\n")

if __name__ == "__main__":
    main()