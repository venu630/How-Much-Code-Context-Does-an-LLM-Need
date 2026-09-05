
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
    _str = str
    str = lambda x=b"": x if type(x) is bytes else _str(x).encode()

 
 
  
 

    sys.setrecursionlimit(100000000)
    threading.stack_size(40960000)
    thread = threading.Thread(target=main)
    thread.start()
    
#from collections import deque, Counter, OrderedDict,defaultdict
#from heapq import nsmallest, nlargest, heapify,heappop ,heappush, heapreplace
#from math import ceil,floor,log,sqrt,factorial,pow,pi
#from bisect import bisect_left,bisect_right
#from decimal import *,threading

  
  
         
        
 
     

    res = 1
    x %= p
        if y&1:
            res = (res*x)%p
        y = y>>1
        x = (x*x)%p1
     

        x, y = y, x % y
     
    
# Check Prime Number or not 
    if (n <= 1) :  
    if (n <= 3) :  
    if (n % 2 == 0 or n % 3 == 0) :  
    i = 5
        if (n % i == 0 or n % (i + 2) == 0) : 
             
        i = i + 6
     


# For getting input from input.txt file 
#sys.stdin = open('input.txt', 'r')  
  
# Printing the Output to output.txt file 
#sys.stdout = open('output.txt', 'w') 

    
    
    s=si()
    a=s[0]+s[1]
    a=int(a)
    b=s[2]+s[3]
    b=int(b)
    
   
    
    [MASK]




# region fastio



    newlines = 0

        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None

        if self.buffer.tell():
             
         

            b = 
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), , self.buffer.seek(ptr)
        self.newlines -= 1
         

        if self.writable:
            
            self.buffer.truncate(0), self.buffer.seek(0)


    """Prints the values to a stream, or to sys.stdout by default."""
    sep, file = kwargs.pop("sep", b" "), kwargs.pop("file", sys.stdout)
    at_start = True
        if not at_start:
            
        
        at_start = False
    
    if kwargs.pop("flush", False):
        file.flush()


   

# endregion

if __name__ == "__main__":
    main()
    #dmain()