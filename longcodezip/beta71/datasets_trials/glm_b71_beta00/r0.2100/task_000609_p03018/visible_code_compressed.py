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




def main():
    s = read()
    ans = 0
    cnt_a = 0
    last_ch = 'C'
    for ch in s:
        if ch == 'A':
            if last_ch != 'A':
                cnt_a = 0
            cnt_a += 1
            last_ch = ch
        [MASK]
    print(ans)




def slow(s):
    ans = 0
    while True:
        x = s.count('ABC')
        if x:
            ans += x
            s = s.replace('ABC', 'BCA')
        else:
            break
    return ans

# region fastio

BUFSIZE = 8192

# ... 












def read_int_array(sep=None, maxsplit=-1):
    return [int(a) for a in read_array(sep, maxsplit)]

# endregion

if __name__ == "__main__":
    main()