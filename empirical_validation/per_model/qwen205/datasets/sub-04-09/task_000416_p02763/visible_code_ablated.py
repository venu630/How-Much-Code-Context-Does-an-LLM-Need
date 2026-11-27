from random import random
class Treap():
    def __init__(self):
        self.data = []
        self.p = []
        self.left = []
        self.right = []
        self.parent = []
        self.root = None

    def find(self, x):
        i = self.root
        [MASK]
    
    def next_place(self):
        self.data.append(None)
        self.p.append(random())
        self.left.append(None)
        self.right.append(None)
        self.parent.append(None)
        return len(self.data) - 1

    def add(self, x):
            self.data = [x]
            self.p = [random()]
            self.left = [None]
            self.right = [None]
            self.parent = [None]
            self.root = 0
            p = self.find(x) 
                i = self.next_place()
                self.data[i] = x
                self.parent[i] = p
                    self.right[p] = i
                    self.left[p] = i
            
            while self.parent[i] != None and self.p[i] < self.p[self.parent[i]]:
                    self.rotateRight(self.parent[i])
                    self.rotateLeft(self.parent[i])
    
    def remove(self, x):
            return None
        i = self.find(x)
            while self.left[i] != None and self.right[i] != None:
                    self.rotateLeft(i)
                    self.rotateRight(i)

                j = None
                j = self.right[i]
                self.parent[j] = self.parent[i]
                j = self.left[i]
                self.parent[j] = self.parent[i]

                self.root = j
                self.left[self.parent[i]] = j
                self.right[self.parent[i]] = j

    def rotateRight(self, u):
        w = self.left[u]
            self.root = w
            self.left[self.parent[u]] = w
            self.right[self.parent[u]] = w
        self.parent[w] = self.parent[u]
        self.left[u] = self.right[w]
            self.parent[self.right[w]] = u
        self.parent[u] = w
        self.right[w] = u
    
    def rotateLeft(self, u):
        w = self.right[u]
            self.root = w
            self.left[self.parent[u]] = w
            self.right[self.parent[u]] = w
        self.parent[w] = self.parent[u]
        self.right[u] = self.left[w]
            self.parent[self.left[w]] = u
        self.parent[u] = w
        self.left[w] = u

    def search(self, l, r):
        i = self.root
        while i != None:
                return True
                i = self.right[i]
                i = self.left[i]
        return False

import sys
def input():
    return sys.stdin.readline().strip()

def order(a):
    return ord(a) - 97

n = int(input())
s = list(input())
q = int(input())

alp = [Treap() for _ in range(26)]
from random import shuffle
l = [i for i in range(n)]
shuffle(l)
for i in l:
    alp[order(s[i])].add(i)

ans = []
for _ in range(q):
    a, b, c = input().split()
    b = int(b) - 1

        alp[order(s[b])].remove(b)
        alp[order(c)].add(b)
        s[b] = c

        c = int(c) - 1
        num = 0
        for i in alp:
                num += 1
        ans.append(num)

for i in ans:
    print(i)