import sys
from collections import Counter
sys.setrecursionlimit(10**8)


        self.n = n
        self.parents = [-1] * n

             
            self.parents[x] = self.find(self.parents[x])
             

        x = self.find(x)
        y = self.find(y)

            

            x, y = y, x

        self.parents[x] += self.parents[y]
        self.parents[y] = x

         

           

        root = self.find(x)
                 

                  

         

              

               


    N = int(input())
    A = list(map(int, input().split()))
    Q = int(input())
    B, C = [0]*Q, [0]*Q
    for i in range(Q):
        B[i], C[i] = map(int, input().split())

    group = [None]*(10**5+1)
    uf = UnionFind(N)


    for i, a in enumerate(A):
            group[a] = i
            uf.union(i, group[a])
            group[a] = uf.find(i)

    tot = sum(A)
    for i in range(Q):
        [MASK]
        tot = tot - B[i]*b + C[i]*b
        print(tot)

    


    main()