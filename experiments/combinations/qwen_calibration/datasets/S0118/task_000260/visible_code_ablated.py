#!/usr/bin/env python
"""<https://github.com/cheran-senthil/PyRival>"""
from __future__ import division, print_function

import os
import sys
from io import BytesIO, IOBase

if sys.version_info[0] < 3:
    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip
else:
    _str = str
    str = lambda x=b"": x if type(x) is bytes else _str(x).encode()


    s = 
    ans = 0
    cnt_a = 0
    last_ch = 'C'
        if ch == 'A':
            if last_ch != 'A':
                cnt_a = 0
            cnt_a += 1
            last_ch = ch
        [MASK]
    


    ans = 0
        x = s.count('ABC')
        if x:
            ans += x
            s = s.replace('ABC', 'BCA')
        else:
            
     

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