
"""

https://atcoder.jp/contests/arc085/tasks/arc085_d

dp[i][x] = indexがxになるまでは1が連続する際の最小スコア

何もない場合
i <= x では1を選ばなくてはいけない　bが1の時0 bが0の時1
i > x では0を選ばなくてはいけない   bが0の時0 1の時1

i == lがある場合
dp[i][r] = min(dp[i-1][t] + l番目で1を選んだ際のスコア)
           t<r
つまり、区間加算と全体最小値がわかればいい
→遅延評価セグメント木…

"""

#遅延評価セグメント木(tree&lazy)を作る。初期値lisを渡す
#defaultで初期化する

def make_LST(lis,default = float("inf")):

    n = 1
    while n < len(lis):
        n *= 2

    tree = [default] * (2*n-1)
    lazy = [0] * (2*n-1)

    for i in range(len(lis)):
        tree[i+n-1] = lis[i]
    for i in range(n-2,-1,-1):
        tree[i] = min(tree[i*2+1] , tree[i*2+2])

    return tree,lazy

def eval_LST(k,l,r,tree,lazy):
    if lazy[k] != 0:
        tree[k] += lazy[k]

    if r-l > 1:
        lazy[2*k+1] += lazy[k]
        lazy[2*k+2] += lazy[k]

    lazy[k] = 0

#add x to [a,b)
def add_LST(a,b,x,tree,lazy,k=0,l=0,r=-1):

    if r < 0:
        n = (len(tree)+1)//2
        r = n

    eval_LST(k,l,r,tree,lazy)

    if b <= l or r <= a:
        return

    if a <= l and r <= b:
        lazy[k] += x
        eval_LST(k,l,r,tree,lazy)
    else:
        add_LST(a,b,x,tree,lazy,2*k+1,l,(l+r)//2)
        add_LST(a,b,x,tree,lazy,2*k+2,(l+r)//2,r)
        tree[k] = min(tree[2*k+1] , tree[2*k+2])

#range_minimum_query(def)
def rmq_LST(a,b,tree,lazy,k=0,l=0,r=-1):
    if r < 0:
        n = (len(tree)+1)//2
        r = n
    if b <= l or r <= a:
        return float("inf")

    eval_LST(k,l,r,tree,lazy)
    if a <= l and r <= b:
        return tree[k]

    vl = rmq_LST(a,b,tree,lazy,2*k+1,l,(l+r)//2)
    vr = rmq_LST(a,b,tree,lazy,2*k+2,(l+r)//2,r)

    return min(vl,vr)

def getfrom_index_LST(index,tree,lazy):
    return rmq_LST(index,index+1,tree,lazy)

def upd_point_LST(index,newnum,tree,lazy):
    oldnum = getfrom_index_LST(index,tree,lazy)
    difference = newnum - oldnum
    add_LST(index,index+1,difference,tree,lazy)


from sys import stdin

N = int(stdin.readline())
b = list(map(int,stdin.readline().split()))
Q = int(stdin.readline())

rlis = [ [] for i in range(N+1) ]
for i in range(Q):

    l,r = map(int,stdin.readline().split())
    rlis[l].append(r)

tmp = [10**9]*(N+1)
tmp[0] = 0
tree,lazy = make_LST(tmp,10**9)

    for i in range(1, N+1):
        # i番目の要素を0にする場合
        # これは、i-1番目までのどこかで1が終わっている状態から遷移する
        # つまり、dp[i][i] = min(dp[i-1][t] for t < i)
        # これは、セグメント木の[0, i)区間の最小値を取得することで得られる
        # その後、i番目の要素を0にした場合のコストを加算する
        # コストは、b[i-1]が1なら1（0と1が不一致）、0なら0（0と0が一致）
        cost0 = b[i-1]
        min_val = rmq_LST(0, i, tree, lazy)
        upd_point_LST(i, min_val + cost0, tree, lazy)

        # i番目の要素を1にする場合
        # これは、i番目を含む区間[l, r]のl=iである操作が存在する場合のみ可能
        # そのような操作が存在する場合、dp[i][r] = dp[i-1][i-1] + cost
        # ここで、costは区間[l, r]を操作することで生じるコスト
        # コストは、区間[l, r]内でbが0である要素の数（1に書き換えるため）
        # この更新は、rの位置に値を記録する必要がある
        # まず、dp[i-1][i-1]の値を取得
        prev_val = getfrom_index_LST(i-1, tree, lazy)
        # 次に、rlis[i]（iを左端とする区間の右端リスト）を処理
        for r in rlis[i]:
            # 区間[i, r]を操作する場合のコストを計算
            # これは、b[i-1:r]のうち0の個数
            # これは、bの累積和を使って高速化する
            # ここでは、事前に累積和を計算しておく
            pass # この部分は、後述の累積和計算の後に実装

    # 上記の実装では、rlis[i]のループ内でコスト計算がO(N)になり、全体でO(N^2)になってしまう
    # これを防ぐために、事前にbの累積和を計算しておく
    # 以下、累積和を計算するコードを追加
    # そして、rlis[i]のループ内でO(1)でコストを計算できるようにする

    # 累積和の計算
    # cumsum[i] = b[0] + b[1] + ... + b[i-1]
    cumsum = [0] * (N + 1)
    for i in range(1, N + 1):
        cumsum[i] = cumsum[i - 1] + b[i - 1]

    # セグメント木を再構築し、dp[0][0] = 0から始める
    # dp[i][x]は、i番目まで見て、最後に1が終わる位置がxであるときの最小コスト
    # x=0は、i番目まで全て0であることを意味する
    # x>0は、i番目までで、x番目が最後の1であることを意味する
    # dp[0][0] = 0
    # dp[0][x>0] = inf
    tmp = [10**9] * (N + 1)
    tmp[0] = 0
    tree, lazy = make_LST(tmp, 10**9)

    for i in range(1, N + 1):
        # Case 1: a[i-1] = 0
        # This means the last '1' must have ended before i.
        # dp[i][i] = min(dp[i-1][t] for t < i) + cost(a[i-1]=0)
        # cost is 1 if b[i-1] is 1, else 0.
        cost0 = 1 if b[i - 1] == 1 else 0
        min_val_prev = rmq_LST(0, i, tree, lazy)
        new_val_0_case = min_val_prev + cost0
        # We update the state where the last '1' ends at i.
        # This state is represented by dp[i][i].
        # We need to update the segment tree at index i.
        # The value at index i in the tree represents dp[i][i].
        # We compare this new value with the existing one and take the minimum.
        current_val_i = getfrom_index_LST(i, tree, lazy)
        if new_val_0_case < current_val_i:
            upd_point_LST(i, new_val_0_case, tree, lazy)

        # Case 2: a[i-1] = 1
        # This can happen if we perform an operation [l, r] with l <= i <= r.
        # The simplest case is an operation starting at i: [i, r].
        # dp[i][r] = dp[i-1][i-1] + cost_of_operation(i, r)
        # cost_of_operation(i, r) is the number of 0s in b[i-1:r].
        # This is (r - i + 1) - (cumsum[r] - cumsum[i-1]).
        # We need to iterate over all r in rlis[i].
        val_at_i_minus_1 = getfrom_index_LST(i - 1, tree, lazy)
        for r in rlis[i]:
            cost_op = (r - i + 1) - (cumsum[r] - cumsum[i - 1])
            new_val_r_case = val_at_i_minus_1 + cost_op
            # Update the state dp[i][r].
            # The segment tree stores dp[i][x] at index x.
            current_val_r = getfrom_index_LST(r, tree, lazy)
            if new_val_r_case < current_val_r:
                upd_point_LST(r, new_val_r_case, tree, lazy)

    # The final answer is the minimum of dp[N][x] for all x in [0, N].
    # This is the minimum value in the segment tree over the range [0, N+1].
    print(rmq_LST(0, N + 1, tree, lazy))

#print (tree,lazy)
print (rmq_LST(0,N+1,tree,lazy))

"""
#verify
n,q = map(int,stdin.readline().split())

tree,lazy = make_LST([0]*n,0)

for i in range(q):
    SS = stdin.readline()
    if SS[0] == "0":
        tmp,s,t,x = map(int,SS.split())
        add_LST(s-1,t,x,tree,lazy)
    else:
        tmp,s,t = map(int,SS.split())
        print ( rsq_LST(s-1,t,tree,lazy) )

"""
    
