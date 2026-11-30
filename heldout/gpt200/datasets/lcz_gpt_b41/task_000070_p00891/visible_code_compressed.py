# ... 












def main():
    rr = []


 
    def f(w,h,p):

        a = [S() for _ in range(h)]
        b = [S() for _ in range(p)]
        im = []

        for l in a:
            t = []
            for c in l:
                k = 0
                [MASK]

                for i in range(6):
                    t.append((k >> i) & 1)
            if len(t) > w:
                t[-6:] = t[len(t)-6+len(t)-w:]
            im.append(t)
 

    # ... 

        pt = []
        for l in b:
            t = []
            for c in l:
                k = 0
                if 'A' <= c <= 'Z':
                    k = ord(c) - ord('A')
                elif 'a' <= c <= 'z':
                    k = ord(c) - ord('a') + 26
                elif '0' <= c <= '9':
                    k = ord(c) - ord('0') + 52
                elif c == '+':
                    k = 62
                else:
                    k = 63
                for i in range(5,-1,-1):
                    t.append((k >> i) & 1)
            pt.append(t[:p])

        pt2 = [[pt[j][i] for j in range(p)] for i in range(p)]
 

    # ... 

        # print('whp',w,h,p)
        # print(pts)
        # print('\n'.join([' '.join(map(str, _)) for _ in ip]))
        # print('')
        # print('\n'.join([' '.join(map(str, _)) for _ in im]))
        # print('')
        # print('\n'.join([' '.join(map(str, _)) for _ in pt]))
 

        return r
 

    while True:
        n,m,l = LI()

        if n == 0:
            break
        rr.append(f(n,m,l))
 

    return '\n'.join(map(str, rr))
 

    # ... 