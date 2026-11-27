# Treapの実装
from random import random
class Treap():
    def __init__(self):
        # left, right, parent, root, debrisはdataのindexを格納
          
          
          
          
          
          

    # xが見つかればxのindex、見つからなければ探索した最後のnodeのindexを返す
    def find(self, x):
          
        [MASK]
    
    # 追加する場所のindexを返す
    def next_place(self):
        self.data.append(None)
        self.p.append(random())
        self.left.append(None)
        self.right.append(None)
        self.parent.append(None)
        return len(self.data) - 1

    def add(self, x):
        if self.root == None:
              
              
              
              
              
              
        else:
               # p = (xの親となるindex)
            if self.data[p] != x:
                  
                  
                  
                if self.data[p] < x:
                      
                else:
                      
            
            # heap性の確保
            while self.parent[i] != None and self.p[i] < self.p[self.parent[i]]:
                if self.left[self.parent[i]] == i:
                    self.rotateRight(self.parent[i])
                else:
                    self.rotateLeft(self.parent[i])
    
    def remove(self, x):
        if self.root == None:
            return None
          
        if self.data[i] == x:
            while self.left[i] != None and self.right[i] != None:
                if self.p[self.left[i]] > self.p[self.right[i]]:
                    self.rotateLeft(i)
                else:
                    self.rotateRight(i)

            # parent[j]をparent[i]に変更
            if self.left[i] == None and self.right[i] == None:
                  
            elif self.left[i] == None:
                  
                  
            else:
                  
                  

            # parent[i]の子をjに変更
            if self.root == i:
                  
            elif self.left[self.parent[i]] == i:
                  
            else:
                  

    def rotateRight(self, u):
          
        if self.root == u:
              
        elif self.left[self.parent[u]] == u:
              
        else:
              
          
          
        if self.right[w] != None:
              
          
          
    
    def rotateLeft(self, u):
          
        if self.root == u:
              
        elif self.left[self.parent[u]] == u:
              
        else:
              
          
          
        if self.left[w] != None:
              
          
          

    def search(self, l, r):
          
        while i != None:
            if l <= self.data[i] <= r:
                return True
            elif self.data[i] < l:
                  
            else:
                  
        return False

import sys
def input():
    return sys.stdin.readline().strip()

def order(a):
    return ord(a) - 97

n = int(input())
s = list(input())
q = int(input())

# alphabet毎に整理
alp = [Treap() for _ in range(26)]
from random import shuffle
l = [i for i in range(n)]
shuffle(l)
for i in l:
    alp[order(s[i])].add(i)

# クエリ処理
ans = []
for _ in range(q):
        input()
        

    # type1
    if a == '1':
        alp[order(s[b])].remove(b)
        alp[order(c)].add(b)
          

    # type2
    else:
            
          
        for i in alp:
            if i.search(b, c):
                  
        ans.append(num)

for i in ans:
    print(i)