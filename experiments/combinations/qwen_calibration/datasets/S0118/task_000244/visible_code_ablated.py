import random #入力整数列Aの生成に使用

    #コンストラクタ
        self.data = data #ノードがもつ数値
        self.left = None #左エッジ
        self.right = None #右エッジ


    #コンストラクタ
        self.root = None #ルートノード初期化
        #数値を持つ配列から二分木を生成
            self.insert(node) #挿入メソッドを使ってノードを挿入する
    #挿入
        n = self.root
        if n == None:
            self.root = Node(data)
            
        else:
            [MASK]
    #検索機能(インターフェース)
        searcher = self._search_bool(search)
        if searcher is None:
             
        elif searcher == True:
             
        elif searcher == False:
             

    #検索機能本体(出力:boolean),深さ優先探索
    #nodeのvisitedはpopで代用
        n = self.root
        if n is None:
             
        else:
            lst = []
            lst.append(n)
                node = lst.pop()
                if node.data == search:
                     
                if node.right is not None:
                    lst.append(node.right)
                if node.left is not None:
                    lst.append(node.left)
             

    #中順探索 l->r->p^n
        if node is not None:
            self.inorder(node.left)
            
            self.inorder(node.right)
import bisect
    
   
    ind = index[A[i]]
    if ind>=0:
        last[i] = last[ind+1]
        index[A[i]] = -1
    else:
        last[i] = A[i]
        index[A[i]] = i
    if first_index[A[i]]<0:
        first_index[A[i]] = i
    next_index = (first_index[last[ind]]+1)%N
    if B.search(next_index):
            if loop[i]==next_index:
                start = i
                
        
    loop.append(next_index)
    B.insert(next_index)
    ind = next_index
    

if K-1>=ll:
    ii = (K-start)%(ll-start)-1+start
    if (K-start)%(ll-start)==0:
        ii+=ll
else:
    ii = K-1
    index[A[i]].append(i)
    if index[A[i]][-1]==i:
        ans.append((str(A[i])))
        i+=1
    else:
        i=index[A[i]][bisect.bisect_left(index[A[i]], i)+1]+1
