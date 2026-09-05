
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
    # Update for position i
    # We need to consider transitions from previous positions
    # dp[i][j] = min cost to have j consecutive 1s ending at position i
    
    # For current position i (1-indexed), we consider what happens
    # We need to maintain dp[i][j] for j from 0 to i
    
    # The key insight: 
    # - If we set position i to '0', then consecutive 1s count becomes 0
    # - If we set position i to '1', then consecutive 1s count becomes previous count + 1
    #   and the cost is the previous count (since cost = number of consecutive 1s immediately preceding)
    
    # We maintain a segment tree where tree[j] = min cost to have j consecutive 1s ending at current position
    
    # For position i:
    # Option 1: set to '0' -> cost = 0, new consecutive count = 0
    #   new_dp[0] = min(all previous states) + 0
    # Option 2: set to '1' -> cost = consecutive count before, new consecutive count = old_count + 1
    #   new_dp[j] = dp[j-1] + (j-1) for j >= 1
    
    # But note: the problem asks for minimum cost to make string alternating after all operations
    # However, looking at the input, we have queries that specify ranges [L,R] but X is unused
    # Re-reading problem: "The queries are processed sequentially" but X is not used...
    # Actually, the problem description seems inconsistent with the code comments
    
    # Looking at the code structure and comments in Japanese:
    # The approach uses a segment tree to maintain dp states
    # For each position i, we need to:
    # 1. Get the minimum value across all states (for setting current to '0')
    # 2. Shift states (for setting current to '1')
    
    # From the comments: 
    # "dp[i][x] = indexがxになるまでは1が連続する際の最小スコア"
    # This suggests dp[i][x] is the minimum cost when we have x consecutive 1s ending at position i
    
    # The algorithm:
    # - Initially, dp[0][0] = 0, others = inf
    # - For each position i from 1 to N:
    #   * To get dp[i][0]: we can come from any dp[i-1][j] by setting position i to '0'
    #     cost = 0, so dp[i][0] = min_j(dp[i-1][j])
    #   * To get dp[i][j] for j >= 1: we set position i to '1', so we must have had j-1 consecutive 1s before
    #     cost = (j-1) (the number of consecutive 1s immediately preceding), so dp[i][j] = dp[i-1][j-1] + (j-1)
    
    # However, maintaining all j up to i would be O(N^2). The segment tree approach optimizes this.
    
    # The key optimization:
    # - When we set position i to '1', the cost for state j is dp[i-1][j-1] + (j-1)
    #   = (dp[i-1][j-1] + (j-1))
    # - This is equivalent to taking the previous dp array, shifting right by 1, and adding (j-1) to each element
    
    # But note: dp[i-1][j-1] + (j-1) = (dp[i-1][j-1] + j) - 1
    # So if we maintain a segment tree where tree[j] = dp[i-1][j] + j, then dp[i][j] for j>=1 is tree[j-1] - 1
    
    # Actually, looking at the code structure, it seems they're using a different formulation.
    
    # Let me re-interpret the comments:
    # "i <= x では1を選ばなくてはいけない bが1の時0 bが0の時1"
    # This suggests that for positions <= x, we must choose 1 if b[i] is 1, etc.
    # But the problem doesn't mention constraints on what values we can choose...
    
    # Wait, re-reading the problem: "The goal is to determine the minimum total cost required to make the string alternating"
    # So we can change any character, but with a cost that depends on the number of consecutive 1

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
    
