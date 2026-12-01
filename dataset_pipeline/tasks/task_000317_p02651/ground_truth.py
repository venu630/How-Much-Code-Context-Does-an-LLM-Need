    while T:
        T-=1
        n = iin()
        a = lin()
        s = input()
        a1, a2 = set(), set()
        for i in range(n):
            if s[i] == '0':
                a1.add(a[i])
            else:
                a2.add(a[i])
        x1 = 0
        x2 = 0
        for i in a1:x1 ^= i
        for i in a2:x2 ^= i
        print(+ (not (x1==x2 or x2 in a1) ))
