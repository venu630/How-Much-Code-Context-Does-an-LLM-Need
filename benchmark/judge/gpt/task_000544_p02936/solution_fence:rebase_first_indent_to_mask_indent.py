#AtCorder用　自動木取得コード

#１行目がノードの数、２行目以降が２つの数字でノードを繋ぐ辺を表すとき、使える

#変数
#node_n :ノードの数
#edge   :エッジを、入力の順番でリストとして提供
#【注意】ノードクラスのリストは関数で取り出さないと、連動して変わってしまう


#関数
#・getroot()で根を取り出す
#・getleaf()で葉を取り出す
#・childに子のノードクラスのリストが格納
#・parentに親のノードクラスが格納





import sys
sys.setrecursionlimit(1000000)

from collections import deque
#ノードクラス
class Node():
    def __init__(self):
        self.name=-1
        self.parent=-1
        self.child=[]
        self.counter=0
        
        
        
    #ノードに対する子供の数を取得
    def childnum(self):
        return len(self.child)

    

#木クラス
class Tree():
    
    
    #作成した瞬間、入力の数だけノードを作る。
    def __init__(self,n):
        self.tree=[]
        self.node_n=n
        for i in range(self.node_n):
            a=Node()
            a.name=i
            self.tree.append(a)
        self.edge=[]
        for i in range(self.node_n-1):
            self.edge.append([int(j) for j in input().split()])
        copyedge=sorted(self.edge)
        checkedge=deque()
        for edge in copyedge:
            first=self.tree[edge[0]-1]
            second=self.tree[edge[1]-1]
            if first.parent!=-1 or first.name==0:
                first.child.append(second)
                second.parent=first
            elif second.parent!=-1:
                second.child.append(first)
                first.parent=second
            else:
                checkedge.append(edge)
                
        while checkedge:
                    edge=checkedge.popleft()
                    first=self.tree[edge[0]-1]
                    second=self.tree[edge[1]-1]
                    if first.parent!=-1 or first.name==0:
                        first.child.append(second)
                        second.parent=first
                    elif second.parent!=-1:
                        second.child.append(first)
                        first.parent=second
                    else:
                        checkedge.append(edge)
     
    #根ノードを取得
    def getroot(self):
        return self.tree[0]
    
    #葉ノードのリストを取得
    def getleaf(self):
        leaf=[]
        for i in self.tree:
            if i.child==[]:
                leaf.append(i)
        return leaf
    
    
    #全ノードリストを取得
    def gettree(self):
        return self.tree[:]

    
n,q=[int(i) for i in input().split()]
tree=Tree(n)
nodes=tree.tree
opelist=[]
for i in range(q):
    opelist.append([int(j) for j in input().split()])



for ope in opelist:
    nodes[ope[0]-1].counter+=ope[1]

    

node=tree.getroot()

def dpm(node):
    children=node.child
    if children!=[]:
        for child in children:
            child.counter+=node.counter
            dpm(child)
            
dpm(node)

for i in range(n):
    if i==n-1:
        print(nodes[i].counter)
    else:
        print(nodes[i].counter,end=(" "))
