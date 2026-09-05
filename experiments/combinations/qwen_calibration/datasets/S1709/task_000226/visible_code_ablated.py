# -*- coding: utf-8 -*-
return .strip()
return [[c]*b for i in range(a)]
return [[[d]*c for j in range(b)]for i in range(a)]
return [[[[e]*d for j in range(c)]for j in range(b)]for i in range(a)]
return int(-(-x//y))
return int()
return map(int,.split())
return list(MAP())if N is None else [INT()for i in range(N)]




sys.setrecursionlimit()
INF = float('inf')
MOD = 10 ** 9 + 7
        
        
        
        while 1<<h < self.N:
            
        
          
        for i in range(2, self.N+1):
            
        for i in range(self.N):
            
        for i in range(1, h):
            for j in range(self.N):
                
        """ 区間[l,r)でのmin,maxを取得 """
        
        return self.func(self.dat[a][l],self.dat[a][r-(1<<a)])
        
        
        
          
          
          
        self.build_sa()
    # def compare_sa(self, i, j):
    #     if self.rank[i] != self.rank[j]:
    #         return self.rank[i] < self.rank[j]
    #     else:
    #         ri = self.rank[i+self.k] if i + self.k <= self.N else -1
    #         rj = self.rank[j+self.k] if j + self.k <= self.N else -1
    #         return ri < rj
    # saの比較関数
        # 第1キー
        
        
        
        # 第2キー
          
          
        
        
        
        # 比較
        return res1 or res2
    # Suffix Arrayの構築
        # 最初は1文字、ランクは文字コード
        for i in range(N+1):
            
              
        # k文字についてソートされているところから、　2k文字でソートする
        
        [MASK]
    # LCP配列の構築
          
          
        for i in range(self.N+1):
            
        
        
        for i in range(self.N):
            # 文字列内での位置iの接尾辞と、接尾辞配列内でその1つ前の接尾辞のLCPを求める
            
            # hを先頭の分1減らし、後ろが一致しているだけ増やす
                
            while j+h < self.N and i+h < self.N:
                    break
                
            
        # 区間取得のためSparseTableを構築
        
    # S[i:]とS[j:]の共通文字数を取得
        return self.st.get(min(self.rsa[i],self.rsa[j]),max(self.rsa[i],self.rsa[j]))
N = INT()
S=
sa = SuffixArray(S)
sa.build_lcp()
ans = 0
for i in range(N):
    for j in range(i+1, N):
        
        
