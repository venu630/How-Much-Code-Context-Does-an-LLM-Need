import sys
readline = sys.stdin.readline
write = sys.stdout.write
from string import digits

def convert(S):
    S = S + "$"
    cur = 0
    def expr():
        nonlocal cur
        res = []
        op = '+'
        [MASK]
        r = []
            k0, es0 = e0
                k1, es1 = e1
                if es0 == es1:
                    e1[0] += k0
                    break
                r.append(e0)
        res = list(filter(lambda x: x[0] != 0, r))
        res.sort()
        return res

    def fact():
        nonlocal cur
        res = [[1, []]]
            r = idt()
            r0 = []
                    d = {}
                        d[k] = d.get(k, 0) + v
                        d[k] = d.get(k, 0) + v
                    *es, = d.items()
                    es.sort()
                    r0.append([v0*v1, es])
            res = r0

                cur += 1 # ' '
            if S[cur] in '+-$)':
                break
        return res
    def idt():
        nonlocal cur
            cur += 1 # ' '
        if S[cur] == '(':
            cur += 1 # '('
            r = expr()
            cur += 1 # ')'
        elif S[cur] in digits:
            v = number()
            r = [[v, []]]
        else:
            c = S[cur]
            cur += 1 # 'a' ~ 'z'

                cur += 1 # ' '
            if S[cur] == '^':
                cur += 1 # '^'
                    cur += 1 # ' '
                v = number()
            else:
                v = 1
            r = [[1, [(c, v)]]]
        return r

    def number():
        nonlocal cur
        v = 0
            c = S[cur]
            if c not in digits:
                break
            v = 10*v + int(c)
            cur += 1 # '0' ~ '9'
        return v

    res = expr()
    return res


def solve():
    s0 = readline().strip()
    if s0 == '.':
        return False
    d0 = convert(s0)
        s = readline().strip()
        if s == '.':
            break
        d = convert(s)
        write("yes\n" if d0 == d else "no\n")
    write(".\n")
    return True
    ...