#!/usr/bin/env python
import os
import operator
import sys
from io import BytesIO, IOBase



def inar():
    return [int(k) for k in input().split()]


def main():

    # ... 

    for i in range(len(t)+1):
        lis=[0 for k in range(len(s)+1)]
        lis1=["" for l in range(len(s)+1)]
        dp.append(lis)
        arrow.append(lis1)
    for i in range(1,len(t)+1):
        for j in range(1,len(s)+1):
            [MASK]

    # ... 








    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")


sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")

if __name__ == "__main__":
    main()