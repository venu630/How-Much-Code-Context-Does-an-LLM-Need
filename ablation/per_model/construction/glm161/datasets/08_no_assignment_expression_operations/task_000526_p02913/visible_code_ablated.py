# -*- coding: utf-8 -*-

import sys

def input(): return sys.stdin.readline().strip()
def list2d(a, b, c): return [[c] * b for i in range(a)]
def list3d(a, b, c, d): return [[[d] * c for j in range(b)] for i in range(a)]
def list4d(a, b, c, d, e): return [[[[e] * d for j in range(c)] for j in range(b)] for i in range(a)]
def ceil(x, y=1): return int(-(-x // y))
def INT(): return int(input())
def MAP(): return map(int, input().split())
def LIST(N=None): return list(MAP()) if N is None else [INT() for i in range(N)]
def Yes(): print('Yes')
def No(): print('No')
def YES(): print('YES')
def NO(): print('NO')
sys.setrecursionlimit(  )
INF = float('inf')
MOD = 10 ** 9 + 7

class SparseTable:

    def __init__(self, A, func):
          
          
          
        while 1<<h < self.N:
              
            
            

        for i in range(2, self.N+1):
                
        for i in range(self.N):
              
        for i in range(1, h):
            for j in range(self.N):
                    
        
    def get(self, l, r):
        """ 区間[l,r)でのmin,maxを取得 """

          
        return self.func(self.dat[a][l], self.dat[a][r-(1<<a)])

class SuffixArray:

    def __init__(self, S):
          
          
          
            
            
            
        self.build_sa()

    # def compare_sa(self, i, j):
    #     if self.rank[i] != self.rank[j]:
    #         return self.rank[i] < self.rank[j]
    #     else:
    #         ri = self.rank[i+self.k] if i + self.k <= self.N else -1
    #         rj = self.rank[j+self.k] if j + self.k <= self.N else -1
    #         return ri < rj

    # saの比較関数
    def compare_sa(self, i, j):
        # 第1キー
        if self.rank[i] == self.rank[j]:    
        elif self.rank[i] < self.rank[j]:    
        else:   
        # 第2キー
                  
                  
        if ri == rj:   
        elif ri < rj:   
        else:   
        # 比較
        return res1 or res2

    # Suffix Arrayの構築
    def build_sa(self):
        from functools import cmp_to_key

        # 最初は1文字、ランクは文字コード
        for i in range(N+1):
              
                    
    
        # k文字についてソートされているところから、　2k文字でソートする
          
        [MASK]
    
    # LCP配列の構築
    def build_lcp(self):

            
            
        for i in range(self.N+1):
              
          
          
        for i in range(self.N):
            # 文字列内での位置iの接尾辞と、接尾辞配列内でその1つ前の接尾辞のLCPを求める
              

            # hを先頭の分1減らし、後ろが一致しているだけ増やす
            if h > 0:
                  
            while j+h < self.N and i+h < self.N:
                if self.S[j+h] != self.S[i+h]:
                    break
                  
              

        # 区間取得のためSparseTableを構築
           
    
    # S[i:]とS[j:]の共通文字数を取得
    def getLCP(self, i, j):
        return self.st.get(min(self.rsa[i], self.rsa[j]), max(self.rsa[i], self.rsa[j]))

N = INT()
S = input()

sa = SuffixArray(S)
sa.build_lcp()

ans = 0
for i in range(N):
    for j in range(i+1, N):
              
           
print(ans)