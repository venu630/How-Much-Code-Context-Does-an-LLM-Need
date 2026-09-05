# -*- coding: utf-8 -*-

import sys

 sys.stdin.readline()
       
           
               
   
 input()
  input()
           
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit(  )
INF = float('inf')
MOD = 10 ** 9 + 7


          
          
          
              
            
            

                
              
                    
        
        """ 区間[l,r)でのmin,maxを取得 """

          
          


          
          
          
            
            
            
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
           

    # Suffix Arrayの構築
        from functools import cmp_to_key

        # 最初は1文字、ランクは文字コード
              
                    
    
        # k文字についてソートされているところから、　2k文字でソートする
          
        [MASK]
    
    # LCP配列の構築

            
            
              
          
          
            # 文字列内での位置iの接尾辞と、接尾辞配列内でその1つ前の接尾辞のLCPを求める
              

            # hを先頭の分1減らし、後ろが一致しているだけ増やす
                  
                    
                  
              

        # 区間取得のためSparseTableを構築
           
    
    # S[i:]とS[j:]の共通文字数を取得
            

N = INT()
S = input()

sa = SuffixArray(S)
sa.build_lcp()

ans = 0
              
           
print(ans)