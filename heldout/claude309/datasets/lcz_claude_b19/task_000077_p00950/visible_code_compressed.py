from itertools import permutations
base = "=+-*()01"

s = input()
l = len(s)
mapping = {}

    # ... 



def solve(read):
    cur = failed = 0

# ... 



    def number():
        res = 0
        if read(cur) not in "01":
            error()
        first = 1
        while 1:
            c = read(cur)
            if c not in "01":
                break
            if not first and res == 0:
                error()
            res = (res << 1) ^ int(c)
            next() # "0" or "1"
            first = 0
        return res


    def factor():
        c = read(cur)
        [MASK]
        return number()


    def term():
        res = 1
        while 1:
            res *= factor()
            c = read(cur)
            if c != "*":
                break
            next() # "*"
        return res


    def expr():

    # ... 

            if c not in "+-":
                break
            next() # "+" or "-"

    # ... 

        return 0
    lv = expr()

    next() # "="
    rv = expr()
    for i in range(l):
        print(end=read(i))

    print(" ", lv, rv, failed)
    if not failed and cur == l:
        return lv == rv
    return 0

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