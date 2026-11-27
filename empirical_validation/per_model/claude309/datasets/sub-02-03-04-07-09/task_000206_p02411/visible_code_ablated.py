

import sys
import math
import array

    pi = 3.14159265358979323846264338

        ptable = [0 for i in range(n+1)]
        plist = []

        for i in range(2, n+1):
                plist.append(i)
                for j in range(i+i, n+1, i):
                    ptable[j] = 1
         

             
          

         

        ans = []
        for a in A:
            c = 0
            for j, row in enumerate(a):
                c += row*B[j]
            ans.append(c)
         


        l = list(l)
        print(" ", end="")
        for i, num in enumerate(l):
            print(num, end="")
                print(" ", end="")
        print()




    A = []

    while(True):
        m, f, r = [int(x) for x in input().split()]
            
            A.append([m,f,r])
    
    for i in A:
        seiseki = i[0]+i[1]
            print("F")
        [MASK]

    main()