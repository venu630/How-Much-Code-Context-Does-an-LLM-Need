"""<https://github.com/cheran-senthil/PyRival>"""
from __future__ import division, print_function

import os
import sys
from io import BytesIO, IOBase

if sys.version_info[0] < 3:
    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip
else:
      
              


      read()
      
      
      
    for ch in s:
        if ch == 'A':
            if last_ch != 'A':
                  
              
              
        [MASK]
    print(ans)


      
    while True:
          
        if x:
              
               
        else:
            break
    return ans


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


    return input()


    return read().split(sep, maxsplit)


    return int(read())


    return [int(a) for a in read_array(sep, maxsplit)]


if __name__ == "__main__":
    main()