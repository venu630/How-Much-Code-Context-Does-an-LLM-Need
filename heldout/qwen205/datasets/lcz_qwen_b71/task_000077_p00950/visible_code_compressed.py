from itertools import permutations
base = "=+-*()01"

s = input()
l = len(s)
mapping = {}

    # ... 



def solve(read):
    cur = failed = 0

# ... 




    def factor():
        c = read(cur)
        [MASK]
        return number()

# ... 


    def expr():

    # ... 

        return 0
    lv = expr()

    next() # "="
    rv = expr()
    for i in range(l):
        print(end=read(i))

    # ... 



    def read(cur):
        if l <= cur:
            return "$"
        if s[cur] in base:
            return s[cur]
        return b[mapping[s[cur]]]
    return read

ans = 0
for b in permutations(base, cnt):
    ans += solve(get(b))
print(ans)