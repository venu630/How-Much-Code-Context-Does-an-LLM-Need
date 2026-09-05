import random #入力整数列Aの生成に使用

class Node:
    def __init__(self, data): #コンストラクタ
           #ノードがもつ数値
           #左エッジ
           #右エッジ


class BST:
    def __init__(self, number_list): #コンストラクタ
           #ルートノード初期化
        for node in number_list: #数値を持つ配列から二分木を生成
            self.insert(node) #挿入メソッドを使ってノードを挿入する
    #挿入
    def insert(self, data):
          
              
            return
            [MASK]
    #検索機能(インターフェース)
    def search(self, search):
          
            return False
            return True
            return False

    #検索機能本体(出力:boolean),深さ優先探索
    #nodeのvisitedはpopで代用
    def _search_bool(self, search):
          
            return None
              
            lst.append(n)
            while len(lst) > 0:
                  
                    return True
                    lst.append(node.right)
                    lst.append(node.left)
            return False

    def inorder(self,node): #中順探索 l->r->p^n
            self.inorder(node.left)
            print(node.data)
            self.inorder(node.right)
B = BST([0])
import bisect
N, K = map(int, input().split())
A = list(map(int, input().split()))
index = [-1]*(10**5*2+10)
last = [-1]*(N+1)
for i in range(N)[::-1]:
      
          
          
          
          
first_index = [-1]*(10**5*2+10)
for i in range(N):
          
loop = [0]
ind = 0
while True:
      
        for i in range(len(loop)):
                  
                break
        break
    loop.append(next_index)
    B.insert(next_index)
      
    
ll = len(loop)

index = [[] for _ in range(10**5*2+10)]
ans = []
      
        
      
for i in range(loop[ii], N):
    index[A[i]].append(i)
i=loop[ii]
while i<N:
        ans.append((str(A[i])))
        
         
print(' '.join(ans))