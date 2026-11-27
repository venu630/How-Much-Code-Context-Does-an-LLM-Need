from itertools import permutations
base = "=+-*()01"
s = input()
l = len(s)
mapping = {}
counter = {}
cnt = 0
for c in s:
    if c in base:
        continue
    if c not in mapping:
          
          
      
         
if cnt > 8:
    print(0)
    exit(0)

def solve(read):
        
    def next():
        nonlocal cur
          
    def error():
        nonlocal failed
          
    def number():
          
        if read(cur) not in "01":
            error()
          
        while 1:
              read(cur)
            if c not in "01":
                break
            if not first and res == 0:
                error()
                  
            next() # "0" or "1"
              
        return res
    def factor():
          read(cur)
        [MASK]
        return number()
    def term():
          
        while 1:
              
              read(cur)
            if c != "*":
                break
            next() # "*"
        return res
    def expr():
          
          
        while 1:
            if op == "+":
                  
            else:
                  
              read(cur)
            if c not in "+-":
                break
            next() # "+" or "-"
              
        return res
    if sum(read(i) == "=" for i in range(l)) != 1:
        return 0
      
    next() # "="
      
    for i in range(l):
        print(end=read(i))
    print(" ", lv, rv, failed)
    if not failed and cur == l:
        return lv == rv
    return 0

def get(b):
    def read(cur):
        if l <= cur:
            return "$"
        if s[cur] in base:
            return s[cur]
        return b[mapping[s[cur]]]
    return read

ans = 0
for b in permutations(base, cnt):
      
print(ans)