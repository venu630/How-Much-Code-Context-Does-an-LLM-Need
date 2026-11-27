import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
input = sys.stdin.readline
mod = 10**9+7
Max = sys.maxsize
def l(): #intのlist
    return list(map(int,input().split()))
def m(): #複数文字
    return map(int,input().split())
def onem(): #Nとかの取得
    return int(input())
def s(x): #圧縮
      
    if len(x) == 0:
        return []
      
      
    for i in range(len(x)-1):
        if aa != x[i+1]:
            a.append([aa,su])
              
              
        else:
              
    a.append([aa,su])
    return a
def jo(x): #listをスペースごとに分ける
    return " ".join(map(str,x))
def max2(x): #他のときもどうように作成可能
    return max(map(max,x))
def In(x,a): #aがリスト(sorted)
      
    if k != len(a) and a[k] ==  x:
        return True
    else:
        return False

def pow_k(x, n):
      
    while n:
        if n % 2:
              
          
          
    return ans

"""
def nibu(x,n,r):
    ll = 0
    rr = r
    while True:
        mid = (ll+rr)//2

    if rr == mid:
        return ll
    if (ここに評価入れる):
        rr = mid
    else:
        ll = mid+1
"""

def Topo_sort(x,y):
              
              
    while S:
          
        yield n
        for i in x[n]:
              
            if co[i] <= 0:
                S.append(i)
    """
    if sum(co.values()) != 0:
        print(1)
        exit()
    else:
        print(0)
        exit()
    """
    #閉路検出(1が存在,0が存在しない)
# g = cl.defaultdict(set)に有向グラフを作成し(g[~] != ~ ,yはノード数) リストが帰ってくる


    #閉路検出(1が存在,0が存在しない)
# g = cl.defaultdict(set)に有向グラフを作成し(g[~] != ~ ,yはノード数) リストが帰ってくる






n,k = m()

g = cl.defaultdict(set)

gb = cl.defaultdict(set)
for i in range(k):
      
      
      
    g[a].add(b)
    gb[b].add(a)

ans = [None for i in range(n)]

for opt in range(n):
    for start in g[opt]:
          
          
          
          
          

        [MASK]

        if cost[opt] >= 0 and cost[opt] < len(ans):
              
              
            while p != start:
                for e in gb[p]:
                    if cost[p] == cost[e] + 1:
                          
                        ans.append()
                        break
if ans[0] == None:
    print(-1)
else:
    print(len(ans))
    for i in ans:
        print(i)