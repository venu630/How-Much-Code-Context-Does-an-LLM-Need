import sys
from collections import Counter
sys.setrecursionlimit()
INF = float("inf")


          
            

        if self.parents[x] < 0:
            return x
        else:
              
            return self.parents[x]

          
          

        if x == y:
            return

        if self.parents[x] > self.parents[y]:
                

          
          

        return -self.parents[self.find(x)]

        return self.find(x) == self.find(y)

          
        return [i for i in range(self.n) if self.find(i) == root]

        return [i for i, x in enumerate(self.parents) if x < 0]

        return len(self.roots())

        return {r: self.members(r) for r in self.roots()}

        return '\n'.join('{}: {}'.format(r, self.members(r)) for r in self.roots())


      input()
       input()
      input()
        
    for i in range(Q):
            input()

      
      


    for i, a in enumerate(A):
        if group[a] is None:
              
        else:
            uf.union(i, group[a])
              

      
    for i in range(Q):
        [MASK]
              
        print(tot)

    return


if __name__ == '__main__':
    main()