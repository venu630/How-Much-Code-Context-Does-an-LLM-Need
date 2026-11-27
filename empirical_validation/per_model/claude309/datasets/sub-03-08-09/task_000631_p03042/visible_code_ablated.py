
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
      
              

return int(input())
return input()
return map(int,input().strip().split(" "))
return list(mi())

    sys.setrecursionlimit(100000000)
    threading.stack_size(40960000)
      
    thread.start()
    

abc='abcdefghijklmnopqrstuvwxyz'
abd={'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6, 'h': 7, 'i': 8, 'j': 9, 'k': 10, 'l': 11, 'm': 12, 'n': 13, 'o': 14, 'p': 15, 'q': 16, 'r': 17, 's': 18, 't': 19, 'u': 20, 'v': 21, 'w': 22, 'x': 23, 'y': 24, 'z': 25}
mod,MOD=1000000007,998244353
vow=['a','e','i','o','u']
dx,dy=[-1,1,0,0],[0,0,1,-1]
return item[0] 
return sorted(l, key=getKey)
return [[num for x in range(m)] for y in range(n)]
return (x and (not(x & (x - 1))) )
return bin(n).replace("0b","")
return [int(i) for i in str(n)]

      
      
    while y > 0:
        if y&1:
              
          
          
    return res

    while y:
              
    return x
    

    if (n <= 1) : return False
    if (n <= 3) : return True
    if (n % 2 == 0 or n % 3 == 0) : return False
      
    while(i * i <= n) : 
        if (n % i == 0 or n % (i + 2) == 0) : 
            return False
            
    return True


  

    
    
    
    
    
    
    
    
   
    
    [MASK]





BUFSIZE = 8192


      

          
          
                 
              

        if self.buffer.tell():
            return self.buffer.read()
        return os.read(self._fd, os.fstat(self._fd).st_size)

        while self.newlines == 0:
              os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
                 
              
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
          
        return self.buffer.readline()

        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)


    """Prints the values to a stream, or to sys.stdout by default."""
           
      
    for x in args:
        if not at_start:
            file.write(sep)
        file.write(str(x))
          
    file.write(kwargs.pop("end", b"\n"))
    if kwargs.pop("flush", False):
        file.flush()


sys.stdin, sys.stdout = FastIO(sys.stdin), FastIO(sys.stdout)
input = lambda: sys.stdin.readline().rstrip(b"\r\n")


if __name__ == "__main__":
    main()
