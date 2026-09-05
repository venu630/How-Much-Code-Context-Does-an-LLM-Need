
"""

https://atcoder.jp/contests/arc086/tasks/arc086_c

対消滅する可能性があるのは同じ深さの点に置かれたビー玉だけ
→1つも残らない or 1つだけ残るである

すなわち、ある深さに関して、そのうち1つ残るのがいくつあるかを数えればよい

1つだけ置く場合→絶対のこる
2つ置く場合→絶対消える
3つ置く場合→3つのLCAが等しくなければ残る

木dpみたいにする？
dp[0] = 一つも含んでいない場合の通り数
dp[1] = 1つ含んでいる場合の通り数

dp[0] = すべての場合 - dp[1]
dp[1] = 1つだけ1を持っている場合

で、子から親に伝播させていく…？
マージテクで計算量削減か？
3sだからそうっぽいな…
3つ以上のマージ書くのだるすぎん？

またはマージの順番をどっかにメモっておく

maxd-d = indexでやる
最長のやつにマージする

dp[maxd-d][1] = 1つだけ元深さdが残っている場合の数
c = 子の数

計算量は？
サイズは高々1しか増えないので可能っぽい
2倍処理がまずい

"""
import sys
mod = 10**9 + 7
sys.setrecursionlimit(200000)

from collections import deque
def NC_Dij(lis,start):

    ret = [float("inf")] * len(lis)
    ret[start] = 0
    
    q = deque([start])
    plis = [i for i in range(len(lis))]

    while len(q) > 0:
        now = q.popleft()

        for nex in lis[now]:

            if ret[nex] > ret[now] + 1:
                ret[nex] = ret[now] + 1
                plis[nex] = now
                q.append(nex)

    return ret,plis

def inverse(a): #aのmodを法にした逆元を返す
    return pow(a,mod-2,mod)


def dfs(v):

    if len(lis[v]) == 0:
        ret = [ 0 for i in range(maxd-dlis[v]+1) ]
        ret[maxd-dlis[v]] = 1
        
        return 1,ret,0

    else:
        #ここがむずすぎる
        #まずcとretを受け取るか
        csum = 0 #cの合計

        len_c_ret = []
        for nex in lis[v]:
            nc,nret,mmm = dfs(nex)
            #print (nex,nc,nret,mmm)
            len_c_ret.append( [len(nret) , nc , nret , mmm ] )
            csum += nc
        len_c_ret.sort()

        #1つしかない場合マージしない
        if len(len_c_ret) == 1:
            
            len_c_ret[0][2].append(pow(2,len_c_ret[0][1],mod) * inverse(pow(2,len_c_ret[0][3] + 1,mod)))
            return len_c_ret[0][1]+1 , len_c_ret[0][2] , len_c_ret[0][3] + 1

        #2つ以上の場合最大のやつにマージする
        for i in range(len(len_c_ret)):
            xxxx = pow(2,len_c_ret[i][3],mod)
            if xxxx > 1:
                for j in range(len(len_c_ret[i][2])):
                    len_c_ret[i][2][j] *= xxxx
                    len_c_ret[i][2][j] %= mod
        
        # マージ処理：最も長い配列（最大深さ）を持つ子に他の子をマージ
        base = len_c_ret[-1][2]  # 最も長い配列（最後の要素）
        base_len = len(base)
        
        for i in range(len(len_c_ret) - 1):
            cur = len_c_ret[i][2]
            cur_len = len(cur)
            
            # 配列の長さを合わせるために0埋め
            if cur_len < base_len:
                cur += [0] * (base_len - cur_len)
            
            # dp配列のマージ：新しい深さでの配置数を計算
            new_base = [0] * base_len
            for j in range(base_len):
                # 現在の深さjでの配置数の更新
                # 親vに新しい子の部分木を統合
                # 深さjの位置に配置する場合の数の更新
                new_base[j] = (base[j] + cur[j]) % mod
                # 両方の部分木から1つずつ選んで同じ深さに配置する場合の消滅処理
                # 2つ以上同じ深さに配置すると消えるため、1つだけ残る場合のみ考慮
                # ここでは既に各深さで0個または1個だけ残る場合をカウントしているため、
                # 単純に和を取ればよい（同じ深さに2個以上置く配置は無効として除外済み）
            
            # ただし、子の部分木間で同じ深さに配置する場合の消滅を考慮する必要がある
            # しかし、dp配列の定義上、各深さで0個または1個だけ残る場合のみを保持しているため、
            # 単純に和を取ればよい
            base = new_base
        
        len_c_ret[-1][2] = base


        len_c_ret[-1][2].append(pow(2,csum,mod))
        return csum+1 , len_c_ret[-1][2] , 0

N = int(input())
p = list(map(int,input().split()))

lis = [ [] for i in range(N+1) ]

for i in range(N):

    #lis[i+1].append(p[i])
    lis[p[i]].append(i+1)

dlis,plis = NC_Dij(lis,0)
maxd = max(dlis)

cc,ans,tmps = dfs(0)
#print (ans)
print (sum(ans) * pow(2,tmps,mod) % mod)
