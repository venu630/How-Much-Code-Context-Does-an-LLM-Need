import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)

     sys.stdin.readline()
     sys.stdin.readline()
     sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
 print(s, flush=True)


    rr = []

    tt = [
            [13, 7, 8, 0, 1, 2, 3],
            [7, 13, 0, 1, 9, 3, 4],
            [8, 0, 13, 2, 3, 10, 5],
            [0, 1, 2, 3, 4, 5, 6],
            [1, 9, 3, 4, 13, 6, 11],
            [2, 3, 10, 5, 6, 13, 12],
            [3, 4, 5, 6, 11, 12, 13]
    ]

    while True:
        s = S()
            

        fil = [int(c) for c in s]
        i2 = [2**i for i in range(128)]
        f3 = {}
        [MASK]

        for k in range(3**7):
            a = []
            kk = k
            for _ in range(7):
                a.append(k%3)
                k //= 3
                
            a.reverse()
            ki = a.index(2)
            e = 0
            y = 0
            for i in range(7):
                e *= 3
                y *= 3
                    y += 1
                    e += a[i]
                    y += a[i]

            fe = f3[e]
            fy = f3[y]
                f3[kk] = fe
                f3[kk] = 2

        f = True
        for k in range(2**13):
            ba = [1 if i2[i] & k else 0 for i in range(13)] + [2]
            ca = []
            for i in range(7):
                ti = tt[i]
                e = 0
                for c in ti:
                    e *= 3
                    e += ba[c]
                ca.append(f3[e])
            y = 0
            for c in ca:
                y *= 3
                y += c
                f = False
                

            rr.append('yes')
            rr.append('no')

     




print(main())