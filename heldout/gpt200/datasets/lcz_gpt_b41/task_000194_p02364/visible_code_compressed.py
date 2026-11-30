#
# 　　  ⋀_⋀　 

#　　  (･ω･)  
# .／ Ｕ ∽ Ｕ＼

#  │＊　合　＊│
#  │＊　格　＊│ 
#  │＊　祈　＊│ 
#  │＊　願　＊│ 
#  │＊　　　＊│ 
#      ￣

#
import sys

# ... 




def MI(): return map(int,input().split())

# ... 


def MI_(): return map(INT_,input().split())

# ... 


def LI_(): return [int(x) - 1 for x in input().split()]

# ... 








def ST(): return input().replace('\n', '')
# UnionFind


class UnionFind():


    def __init__(self, n):
        self.nodes=[-1] * n  # nodes[x]: 負なら、絶対値が木の要素数

# ... 



    def unite(self, x, y):
        root_x=self.get_root(x)
        root_y=self.get_root(y)
        # 根が同じなら変わらない
        # if root_x == root_y:
        # pass
        [MASK]


 
def main():
    N,M = MI()
    uf=UnionFind(N)
    get_root, unite, nodes=uf.get_root, uf.unite, uf.nodes
 

    edge = []
    for i in range(M):
        s,t,c = MI()
        edge.append((c,s,t))
 

    # ... 

    ans = 0
    for cost,u,v in edge:
        if get_root(u)!=get_root(v):
            unite(u,v)
            ans += cost
 

    print(ans)
if __name__ == '__main__':
    main()
"""

 N,M = MI()
    edge = [[] for _ in range(N)]
    for i in range(M):
        s,t,c = MI()
        edge[s].append((c,t))
        edge[t].append((c,s))
    pri_queue = edge[0]

    # ... 