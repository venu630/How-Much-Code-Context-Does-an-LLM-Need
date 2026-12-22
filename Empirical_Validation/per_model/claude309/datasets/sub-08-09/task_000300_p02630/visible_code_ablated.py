import sys
from collections import Counter
sys.setrecursionlimit()
INF = float("inf")


class UnionFind():
    def __init__(self, n):
          
            

    def find(self, x):
        if self.parents[x] < 0:
            return x
        else:
              
            return self.parents[x]

    def union(self, x, y):
          
          

        if x == y:
            return

        if self.parents[x] > self.parents[y]:
                

          
          

    def size(self, x):
        return -self.parents[self.find(x)]

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def members(self, x):
          
        return [i for i in range(self.n) if self.find(i) == root]

    def roots(self):
        return [i for i, x in enumerate(self.parents) if x < 0]

    def group_count(self):
        return len(self.roots())

    def all_group_members(self):
        return {r: self.members(r) for r in self.roots()}

    def __str__(self):
        return '\n'.join('{}: {}'.format(r, self.members(r)) for r in self.roots())


def main():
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