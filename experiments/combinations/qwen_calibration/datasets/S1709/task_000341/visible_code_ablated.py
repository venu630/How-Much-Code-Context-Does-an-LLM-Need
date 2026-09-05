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
        
        
        
        
            return
        # rank が小さい方が下
        [MASK]
        """
        x が属する木の root
        :param x:
        :return:
        """
            return x
        
        
        
        return root
        """
        x が属する木のノード数
        :param x:
        :return:
        """
        return self._sizes[self.find(x)]
        """
        :param x:
        :return:
        """
        # 経路圧縮
        self.find(x)
        return self._weights[x]
        """
        (y の重み) - (x の重み)
        :param x:
        :param y:
        :return:
        """
            return self.weight(y)-self.weight(x)
        return float('inf')
N,M=list(map(int,.split()))
P=list(map(int,.split()))
uf = WeightedUnionFind(range(N + 1))
for _ in range(M):
    
    uf.unite(x,y,0)
ans = 0
for i in range(N):
        
