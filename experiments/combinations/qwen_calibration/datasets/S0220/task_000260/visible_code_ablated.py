#!/usr/bin/env python
"""<https://github.com/cheran-senthil/PyRival>"""
from __future__ import division, print_function

import os
import sys
from io import BytesIO, IOBase

    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip
      
              


      read()
      
      
      
                  
              
              
        [MASK]
    print(ans)


      
          
              
               
            
     

# region fastio

BUFSIZE = 8192


      

          
          
                 
              

             self.buffer.read()
         os.read(self._fd, os.fstat(self._fd).st_size)

              os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
                 
              
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
          
         self.buffer.readline()

            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)


    """Prints the values to a stream, or to sys.stdout by default."""
           
      
            file.write(sep)
        file.write(str(x))
          
    file.write(kwargs.pop("end", b"\n"))
        file.flush()


sys.stdin, sys.stdout = FastIO(sys.stdin), FastIO(sys.stdout)
input = lambda: sys.stdin.readline().rstrip(b"\r\n")


     input()


     read() 


     read()


          

# endregion

    main()