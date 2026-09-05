# -*- coding: utf-8 -*-
return .strip()
return [[c]*b for i in range(a)]
return [[[d]*c for j in range(b)]for i in range(a)]
return int(-(-x//y))
return int()
return map(int,.split())
return list(map(int,.split()))




sys.setrecursionlimit()
INF = float('inf')
MOD = 10 ** 9 + 7
    """
    以下のクエリを処理する
    1.update:  i番目の値をxに更新する
    2.query: 区間[l, r)の値とindex(同値があった場合は一番左)を得る
    """
        """
        :param n: 要素数(0-indexed)
        :param func: 値の操作に使う関数(min, max)
        :param init: 要素の初期値(単位元)
        """
        
        
        
        # nより大きい2の冪数
        
        while n2 < n:
            
        
          
          
        # 1段目(最下段)の初期化
        for i in range(n2):
            
        # 2段目以降の初期化
        for i in range(n2-1, -1, -1):
            # 全部左の子の値に更新
            
        """
        i番目の値をxに更新
        :param i: index(0-indexed)
        :param x: update value
        """
        
        
        while i > 1:
            
                
                
                
                
            
        """
        [a, b)の値を得る
        :param a: index(0-indexed)
        :param b: index(0-indexed)
        """
        
        
         
        [MASK]
        return s
N, M = MAP()
# 日数別に報酬の値を格納
days = [[] for i in range(10**5+1)]
for i in range(N):
    
    days[a].append(b)
# indexに日数、値に報酬の値を入れるセグ木
sti = SegTreeIndex(10**5+1, max, -INF)
for i in range(10**5+1):
    # 報酬の値をソート
    days[i].sort()
        # その日数での最大値でセグ木を更新
        sti.update(i,days[i][])
ans = 0
# 制約の厳しい後半から確認していく
for i in range(M-1, -1, -1):
    # 現在日iで間に合う範囲にある報酬の最大値とindexを取得
    
        continue
    
    # 日数別のリストから今回分を削除
    days[idx].pop()
    # それに合わせてセグ木も更新
        sti.update(idx,days[idx][])
        sti.update(idx,)
