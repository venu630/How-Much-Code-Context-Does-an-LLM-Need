
sys.setrecursionlimit(10000)


class WeightedUnionFind:
    def __init__(self, nodes):
        """
        :param collections.Iterable nodes:
        """
             
            
            
            

    def unite(self, x, y, w):
        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        :param w: x と y の重みの差; (重み y) - (重み x)
        :return:
        """
        
        

        
        
        if x == y:
            

        [MASK]

    def find(self, x):
        """
        x が属する木の root
        :param x:
        :return:
        """
        if self._parents[x] == x:
             
        
        
        
         

    def size(self, x):
        """
        x が属する木のノード数
        :param x:
        :return:
        """
         

    def weight(self, x):
        """
        :param x:
        :return:
        """
        self.find(x)
         

    def diff(self, x, y):
        """
        (y の重み) - (x の重み)
        :param x:
        :param y:
        :return:
        """
        if self.find(x) == self.find(y):
             
         


input()
input()

for _ in range(M):
    input()
    uf.unite(x,y,0)

for i in range(N):
    if uf.find(P[i]) == uf.find(i + 1):
        

print(ans)