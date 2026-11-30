# ... 












def main():
    rr = []


 
    def f(w,h,p):

    # ... 

        for l in a:
            t = []
            for c in l:
                k = 0
                [MASK]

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

    # ... 

        # print('whp',w,h,p)
        # print(pts)
        # print('\n'.join([' '.join(map(str, _)) for _ in ip]))
        # print('')
        # print('\n'.join([' '.join(map(str, _)) for _ in im]))
        # print('')
        # print('\n'.join([' '.join(map(str, _)) for _ in pt]))
 

        return r
 

    # ... 

    return '\n'.join(map(str, rr))
 

    # ... 