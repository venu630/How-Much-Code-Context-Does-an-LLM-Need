
import sys

def input(): return sys.stdin.readline().strip()
def list2d(a, b, c): return [[c] * b for i in range(a)]
def list3d(a, b, c, d): return [[[d] * c for j in range(b)] for i in range(a)]
def ceil(x, y=1): return int(-(-x // y))
def INT(): return int(input())
def MAP(): return map(int, input().split())
def LIST(): return list(map(int, input().split()))
def Yes(): print('Yes')
def No(): print('No')
def YES(): print('YES')
def NO(): print('NO')
sys.setrecursionlimit(  )
INF = float('inf')
MOD = 10 ** 9 + 7

class SegTreeIndex:
    """
    以下のクエリを処理する
    1.update:  i番目の値をxに更新する
    2.query: 区間[l, r)の値とindex(同値があった場合は一番左)を得る
    """
 
    def __init__(self, n, func, init):
        """
        :param n: 要素数(0-indexed)
        :param func: 値の操作に使う関数(min, max)
        :param init: 要素の初期値(単位元)
        """
          
          
          
          
        while n2 < n:
              
          
              
              
        for i in range(n2):
              
        for i in range(n2-1, -1, -1):
              

    def update(self, i, x):
        """
        i番目の値をxに更新
        :param i: index(0-indexed)
        :param x: update value
        """
          
          
        while i > 1:
                  
            if self.func(self.tree[left], self.tree[right]) == self.tree[left]:
                    
                    
            else:
                    
                    
              

    def query(self, a, b):
        """
        [a, b)の値を得る
        :param a: index(0-indexed)
        :param b: index(0-indexed)
        """
            
            
           
        [MASK]
        return s

N, M = MAP()
days = [[] for i in range(10**5+1)]
for i in range(N):
       
    days[a].append(b)

sti = SegTreeIndex(10**5+1, max, -INF)
for i in range(10**5+1):
    days[i].sort()
    if len(days[i]):
        sti.update(i, days[i][])

ans = 0
for i in range(M-1, -1, -1):
        
    if val == -INF:
        continue
      
    days[idx].pop()
    if len(days[idx]):
        sti.update(idx, days[idx][])
    else:
        sti.update(idx, )
print(ans)