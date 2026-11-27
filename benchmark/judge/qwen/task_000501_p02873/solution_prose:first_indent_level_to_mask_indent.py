#!/usr/bin/env python
from __future__ import division, print_function

import os
import sys
from io import BytesIO, IOBase

if sys.version_info[0] < 3:
    from __builtin__ import xrange as range
    from future_builtins import ascii, filter, hex, map, oct, zip


def main():
    s = input()

    g = []

    p = ' '
    o = 0
    for c in s:
        if p == c:
            o += 1 
        else:
            if p != ' ':
                g.append([p, o])
            o = 1
        p = c
    g.append([p, o])

    s = c = 0
    # Process the groups to compute minimum sum
    # Each group is [char, count]
    # We'll assign values based on runs of '<' and '>'
    # For a run of k '<', we need k+1 increasing numbers
    # For a run of k '>', we need k+1 decreasing numbers
    
    # We'll use the idea: for each position, the value is max(length of consecutive '<' ending here, length of consecutive '>' starting here)
    # But more efficiently: process groups and assign values optimally
    
    # Alternative approach: 
    # Let left[i] = length of consecutive '<' ending at position i (including position i)
    # Let right[i] = length of consecutive '>' starting at position i (including position i)
    # Then a[i] = max(left[i], right[i])
    
    # But we can do it with groups:
    # For a group of '<' with count k: positions 0..k-1 (relative to group start) get values 0,1,...,k
    # For a group of '>' with count k: positions 0..k-1 get values k, k-1, ..., 0
    
    # However, adjacent groups need to be consistent
    
    # Better approach: 
    # We know that the optimal solution assigns each position i a value equal to 
    # max( length of consecutive '<' ending at i, length of consecutive '>' starting at i )
    
    # Let's compute:
    # left_inc[i] = number of consecutive '<' ending at position i (0-indexed for positions 0 to N-2)
    # right_dec[i] = number of consecutive '>' starting at position i
    
    # But since we have groups, we can process each group and handle boundaries
    
    # Actually, standard solution for this problem:
    # For each position i (0-indexed from 0 to N-1), 
    # a[i] = max( length of consecutive '<' ending at i, length of consecutive '>' starting at i )
    # where:
    #   consecutive '<' ending at i: if i==0, then 0 if S[0]=='>', else 1+... 
    #   consecutive '>' starting at i: if i==N-1, then 0, else ...
    
    # We can compute:
    # left[i] for i in 0..N-1: 
    #   left[0] = 0
    #   for i from 1 to N-1: 
    #       if S[i-1] == '<', left[i] = left[i-1] + 1
    #       else left[i] = 0
    # right[i] for i in 0..N-1:
    #   right[N-1] = 0
    #   for i from N-2 down to 0:
    #       if S[i] == '>', right[i] = right[i+1] + 1
    #       else right[i] = 0
    
    # Then a[i] = max(left[i], right[i])
    # Sum = sum(a[i] for i in 0..N-1)
    
    # But N can be up to 500000, so we need O(N)
    
    # Let's do it without storing arrays:
    n = len(s) + 1
    
    # Compute left array
    left = [0] * n
    for i in range(1, n):
        if s[i-1] == '<':
            left[i] = left[i-1] + 1
        else:
            left[i] = 0
    
    # Compute right array
    right = [0] * n
    for i in range(n-2, -1, -1):
        if s[i] == '>':
            right[i] = right[i+1] + 1
        else:
            right[i] = 0
    
    # Sum up max(left[i], right[i])
    total = 0
    for i in range(n):
        total += max(left[i], right[i])
    
    s = total

    print(s)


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


def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
    sep, file = kwargs.pop("sep", " "), kwargs.pop("file", sys.stdout)
    at_start = True
    for x in args:
        if not at_start:
            file.write(sep)
        file.write(str(x))
        at_start = False
    file.write(kwargs.pop("end", "\n"))
    if kwargs.pop("flush", False):
        file.flush()


if sys.version_info[0] < 3:
    sys.stdin, sys.stdout = FastIO(sys.stdin), FastIO(sys.stdout)
else:
    sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)

input = lambda: sys.stdin.readline().rstrip("\r\n")

# endregion

if __name__ == "__main__":
    main()
