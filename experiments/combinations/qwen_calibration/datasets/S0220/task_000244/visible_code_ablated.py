import random #入力整数列Aの生成に使用

    #コンストラクタ
           #ノードがもつ数値
           #左エッジ
           #右エッジ


    #コンストラクタ
           #ルートノード初期化
        #数値を持つ配列から二分木を生成
            self.insert(node) #挿入メソッドを使ってノードを挿入する
    #挿入
          
              
            
            [MASK]
    #検索機能(インターフェース)
          
             
             
             

    #検索機能本体(出力:boolean),深さ優先探索
    #nodeのvisitedはpopで代用
          
             
              
            lst.append(n)
                  
                     
                    lst.append(node.right)
                    lst.append(node.left)
             

    #中順探索 l->r->p^n
            self.inorder(node.left)
            print(node.data)
            self.inorder(node.right)
B = BST([0])
import bisect
N, K = map(int, input().split())
A = list(map(int, input().split()))
index = [-1]*(10**5*2+10)
last = [-1]*(N+1)
      
          
          
          
          
first_index = [-1]*(10**5*2+10)
          
loop = [0]
ind = 0
      
                  
                
        
    loop.append(next_index)
    B.insert(next_index)
      
    
ll = len(loop)

index = [[] for _ in range(10**5*2+10)]
ans = []
      
        
      
    index[A[i]].append(i)
i=loop[ii]
        ans.append((str(A[i])))
        
         
print(' '.join(ans))