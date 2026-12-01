import os
import sys
from io import BytesIO, IOBase
# from collections import defaultdict as dd
# from collections import deque as dq
# import itertools as it
# from math import sqrt, log, log2
# from fractions import Fraction

def main():
    t = 1
    A, B, C = map(int, input().split())
    K = int(input())

    # We can try all possible ways to distribute the K operations
    # among the three cards. Since K is at most 7, this is feasible.
    # We need to find at least one distribution where:
    # B * 2^op_b > A * 2^op_a
    # C * 2^op_c > B * 2^op_b
    # and op_a + op_b + op_c <= K

    # Let's iterate through all possible numbers of operations for each card.
    # op_a: operations on red card (A)
    # op_b: operations on green card (B)
    # op_c: operations on blue card (C)
    for op_a in range(K + 1):
        for op_b in range(K + 1 - op_a):
            op_c = K - op_a - op_b
            if op_c < 0:
                continue

            new_A = A * (2 ** op_a)
            new_B = B * (2 ** op_b)
            new_C = C * (2 ** op_c)

            if new_B > new_A and new_C > new_B:
                print("Yes")
                return

    print("No")
            
        # b>g>r
        # if b>g>r:
        #     print('Yes')
        # else:
        # elif g>r:
        #     while b <= g and k:
        #         b <<= 1
        #         k -= 1
            
        #     if k == 0 and b<= g:
        #         print('No')
        #     else:
        #         print('Yes')

        # elif b > r:
        #     while g <= r and k:
        #         g <<= 1
        #         k -= 1
            
        #     if k == 0 and g<= r:
        #         print('No')
        #     elif g >= b:
        #         print('No')
        #     else:
        #         print('Yes')
        
        # else:





        




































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
