"""
NTC here
"""
 
 
#!/usr/bin/env python
import os
import sys
from io import BytesIO, IOBase

profile = 0
pypy = 1
 
 
def iin(): return int(input())


def lin(): return list(map(int, input().split()))


def main():
    T = iin()
    for _ in range(T):
        N = iin()
        A = lin()
        S = input()

        # possible = set of x values that can occur under optimal play
        # Person 1 (S=1): picks to maximize, so new_set = union of choices
        # Person 0 (S=0): picks to minimize, so new_set = Person 0 picks best per x
        # Use set of possible x: Person 1 expands, Person 0 can reduce

        possible = {0}
        for i in range(N):
            a = A[i]
            s = S[i]
            if s == '1':
                new_possible = set()
                for x in possible:
                    new_possible.add(x)
                    new_possible.add(x ^ a)
                possible = new_possible
            else:
                new_possible = set()
                for x in possible:
                    # Person 0 picks: prefer 0, else keep x
                    if (x ^ a) == 0:
                        new_possible.add(x ^ a)
                    elif x == 0:
                        new_possible.add(x)
                    else:
                        new_possible.add(x)
                        new_possible.add(x ^ a)
                possible = new_possible

        print(0 if 0 in possible and len(possible) == 1 else 1)
        # print(a1, a2, x1, x2)
    

        

                

        

 
 
 
 
 
 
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
 
if pypy:
    sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
    input = lambda: sys.stdin.readline().rstrip("\r\n")
 
# endregion
 
if __name__ == "__main__":
    if profile:
        import cProfile
        cProfile.run('main()')
    else:
        main()
