#!/usr/bin/env python
from __future__ import division, print_function
import os
import sys
import decimal
from io import BytesIO, IOBase
if sys.version_info[0] < 3:
    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip
def main():
      
       
       
       
       
       
       
       
       
    for _ in range(n):
            
        if y <= 0:
              
              
        if y >= 0:
              
              
        [MASK]
        if x >= 0:
              
              
            if y >= 0:
                  
                  
            if y <= 0:
                  
                  
              
    
# region fastio
class FastIO(IOBase):
      
    def __init__(self, file):
          
          
                 
              
    def read(self):
        while True:
              
            if not b:
                break
              
            self.buffer.seek(0, 2), , self.buffer.seek(ptr)
          
        return 
    def readline(self):
        while self.newlines == 0:
              
                 
              
            self.buffer.seek(0, 2), , self.buffer.seek(ptr)
          
        return 
    def flush(self):
        if self.writable:
            
            self.buffer.truncate(0), self.buffer.seek(0)
class IOWrapper(IOBase):
    def __init__(self, file):
          
          
          
            
           
           
def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
           
      
    for x in args:
        if not at_start:
            
        
          
    
    if kwargs.pop("flush", False):
        file.flush()
if sys.version_info[0] < 3:
        
else:
        
   
# endregion
if __name__ == "__main__":
    main()