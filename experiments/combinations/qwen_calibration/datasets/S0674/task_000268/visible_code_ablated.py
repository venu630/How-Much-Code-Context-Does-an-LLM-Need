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
from __future__ import division, print_function
import os,sys
from io import BytesIO, IOBase
if sys.version_info[0] < 3:
    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip
else:
      
              
def ii(): return int()
def si(): return 
def mi(): return map(int,.strip().split(" "))
def li(): return list(mi())
def dmain():
    sys.setrecursionlimit(100000000)
    threading.stack_size(40960000)
      
    thread.start()
#from collections import deque, Counter, OrderedDict,defaultdict
#from heapq import nsmallest, nlargest, heapify,heappop ,heappush, heapreplace
#from math import ceil,floor,log,sqrt,factorial,pow,pi
#from bisect import bisect_left,bisect_right
#from decimal import *,threading
def getKey(item): return item[0] 
def sort2(l):return sorted(l, key=getKey)
def d2(n,m,num):return [[num for x in range(m)] for y in range(n)]
def isPowerOfTwo (x): return (x and (not(x & (x - 1))) )
def decimalToBinary(n): return bin(n).replace("0b","")
def ntl(n):return [int(i) for i in str(n)]
def powerMod(x,y,p):
      
      
    while y > 0:
        if y&1:
              
          
          
    return res
def gcd(x, y):
    while y:
              
    return x
def isPrime(n) : # Check Prime Number or not 
    if (n <= 1) : return False
    if (n <= 3) : return True
    if (n % 2 == 0 or n % 3 == 0) : return False
      
    while(i * i <= n) : 
        if (n % i == 0 or n % (i + 2) == 0) : 
            return False
            
    return True
# For getting input from input.txt file 
#sys.stdin = open('input.txt', 'r')  
# Printing the Output to output.txt file 
#sys.stdout = open('output.txt', 'w') 
def main():
    
    
    
    
    
    [MASK]
# region fastio
class FastIO(IOBase):
      
    def __init__(self, file):
          
          
                 
              
    def read(self):
        if self.buffer.tell():
            return 
        return 
    def readline(self):
        while self.newlines == 0:
              
                 
              
            self.buffer.seek(0, 2), , self.buffer.seek(ptr)
          
        return 
    def flush(self):
        if self.writable:
            
            self.buffer.truncate(0), self.buffer.seek(0)
def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
           
      
    for x in args:
        if not at_start:
            
        
          
    
    if kwargs.pop("flush", False):
        file.flush()
   
# endregion
if __name__ == "__main__":
    main()
    #dmain()