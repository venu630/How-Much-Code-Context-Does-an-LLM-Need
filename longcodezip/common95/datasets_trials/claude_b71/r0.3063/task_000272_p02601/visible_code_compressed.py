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
    [MASK]
            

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
 

        # ... 


# region fastio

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
# endregion
 
if __name__ == "__main__":
    main()