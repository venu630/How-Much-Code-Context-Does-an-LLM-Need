import sys

sys.setrecursionlimit(  )
input = sys.stdin.readline
f_inf = float('inf')
mod = 998244353


class SegTree:
    """
    init(init_val, ide_ele): 配列init_valで初期化 O(N)
    update(k, x): k番目の値をxに更新 O(N)
    query(l, r): 区間[l, r)をsegfuncしたものを返す O(logN)
    """

    def __init__(self, init_val, segfunc, ide_ele):
        """
        init_val: 配列の初期値
        segfunc: 区間にしたい操作
        ide_ele: 単位元
        n: 要素数
        num: n以上の最小の2のべき乗
        tree: セグメント木(1-index)
        """
          
          
          
              
              
        # 配列の値を葉にセット
        for i in range(n):
                
        # 構築していく
        for i in range(self.num - 1, 0, -1):
                     

    def update(self, k, x):
        """
        k番目の値をxに更新
        k: index(0-index)
        x: update value
        """
          
          
        while k > 1:
                   
              

    def query(self, left, right):
        """
        [left, right)のsegfuncしたものを得る
        left: index(0-index)
        right: index(0-index)
        """
          
          
          
        while left < right:
            if left & 1:
                   
                  
            if right & 1:
                     
              
              
        return res


def resolve():
    """ 愚直解 """
                
      
    for i in range(1, n + 1):
            
        for prev in range(i):
            for j in range(s + 1):
                  
                if a + j > s:
                    continue
                    
                    
    print(dp)
      
    for i in range(1, n + 1):
          
          
    print(res)


def resolve2():
    """ DP + セグ木 """
                
      
                     
    cnt_num[0].update(0, 1)
    [MASK]

      
    for i in range(1, n + 1):
          
          
    print(res)


if __name__ == '__main__':
        input()
       input()
    resolve2()