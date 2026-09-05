import sys

sys.setrecursionlimit(10000)
INF = float('inf')


        """
        :param collections.Iterable nodes:
        """
               
               
               
        # 直近の親からの重み。root なら 0
               

        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        :param w: x と y の重みの差; (重み y) - (重み x)
        :return:
        """
        # それぞれの root をくっつけたいので root 間の重みに変換
        # x が上、y が下
          
          

          
          
            

        # rank が小さい方が下
        [MASK]

        """
        x が属する木の root
        :param x:
        :return:
        """
             
          
          
          
         

        """
        x が属する木のノード数
        :param x:
        :return:
        """
         

        """
        :param x:
        :return:
        """
        # 経路圧縮
        self.find(x)
         

        """
        (y の重み) - (x の重み)
        :param x:
        :param y:
        :return:
        """
               
         


N, M = list(map(int, input().split()))
P = list(map(int, input().split()))

uf = WeightedUnionFind(range(N + 1))
        input()
    uf.unite(x, y, 0)

ans = 0
          

print(ans)