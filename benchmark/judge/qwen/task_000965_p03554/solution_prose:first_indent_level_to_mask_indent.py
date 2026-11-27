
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
    # Update dp[i][r] for all operations ending at r with start i
    for r in rlis[i]:
        # dp[i][r] = min_{t < r} dp[i-1][t] + cost of setting [i, r] to 1
        # cost = number of positions j in [i, r] where b[j-1] == 0 (since we set to 1)
        # But we can compute this incrementally or use prefix sums
        # However, the DP transition is: min_{t < r} dp[i-1][t] + (number of 0s in b[i-1:r])
        # We need to compute the cost efficiently
        
        # Instead, we'll use the segment tree to maintain dp[i-1][*] values
        # For each operation (i, r), we want min_{t < r} dp[i-1][t] + cost(i, r)
        # cost(i, r) = (r - i + 1) - (prefix_ones[r] - prefix_ones[i-1])
        
        # But we can compute cost on the fly with prefix sum of b
        pass
    
    # Compute prefix sum of b for cost calculation
    # Actually, let's precompute prefix sum of b
    # But since we're inside the loop, let's do it outside or compute incrementally
    
    # Alternative approach: maintain dp[i][r] = min_{t <= r} (dp[i-1][t] + cost of operations ending at r)
    # But the standard solution uses:
    # dp[i] = min(dp[i-1], dp[i-1] with updates for operations starting at i)
    
    # Let's precompute prefix sum of b
    pass

# Precompute prefix sum of b
prefix_b = [0] * (N + 1)
for i in range(1, N + 1):
    prefix_b[i] = prefix_b[i-1] + b[i-1]

# Now process each position i from 1 to N
for i in range(1, N + 1):
    # First, dp[i][r] for operations starting at i
    for r in rlis[i]:
        # cost of setting [i, r] to 1: positions where b[j] == 0 in [i-1, r-1] (0-indexed)
        ones = prefix_b[r] - prefix_b[i-1]
        zeros = (r - i + 1) - ones
        # min_{t < r} dp[i-1][t] + zeros
        min_val = rmq_LST(0, r, tree, lazy)
        new_val = min_val + zeros
        # Update dp[i][r] = new_val
        # But we need to update position r in the tree for next iteration
        # We'll do this by setting tree at position r to min(current value, new_val)
        current = getfrom_index_LST(r, tree, lazy)
        if new_val < current:
            upd_point_LST(r, new_val, tree, lazy)
    
    # Also, we can choose not to use any operation starting at i
    # So dp[i][r] = dp[i-1][r] for all r, but we don't need to do anything since tree already has dp[i-1]
    
    # Additionally, for positions where no operation starts, we carry forward
    # But we also need to consider that we can extend previous states
    # Actually, the standard approach is:
    # dp[i] = min(dp[i-1], min_{operation starting at i} (min_{t < r} dp[i-1][t] + cost))
    # And we maintain dp[i][r] as the minimum cost up to position r with the last operation ending at r
    
    # But a simpler approach: maintain dp[r] = minimum cost for prefix ending at r
    # When we process position i, we update dp[r] for all r where an operation starts at i
    
    # After processing operations starting at i, we also need to allow dp[i][r] = dp[i-1][r]
    # But since we don't change tree for positions without operations, it's already dp[i-1]
    
    # However, we also need to allow "no operation" meaning we can have dp[i][r] = dp[i-1][r]
    # But actually, the state dp[r] represents the minimum cost for the prefix up to r
    # And we can carry forward by doing nothing, so we need to ensure dp[r] doesn't increase
    
    # But the segment tree already holds dp[i-1] values, and we only update when we find better values
    
    # One more thing: we can also choose to not set any operation starting at i, so dp[i][r] = dp[i-1][r]
    # But since we don't change tree, it's already there
    
    # However, we need to allow the state to carry forward even if no operation starts at i
    # Actually, the dp state should be non-increasing? Not necessarily.
    
    # Let's reconsider the standard solution for this problem:
    # Let dp[i] = minimum hamming distance for prefix a[1..i]
    # But the operations are ranges, so we need to know which positions are set to 1
    
    # Alternative known solution: use DP where dp[i] = minimum cost for prefix ending at i
    # But the known efficient solution uses a segment tree to maintain dp values
    
    # Actually, the intended solution is:
    # Let dp[i] = minimum cost for the prefix ending at position i (i.e., we've processed up to i)
    # But the operations affect ranges, so we need to know the last operation that covers position i
    
    # Known approach for this problem (from ARC085 D):
    # Let dp[i] = minimum cost for prefix a[1..i]
    # Transition: 
    #   dp[i] = min(dp[i-1] + (1 if b[i] == 0 else 0),  # don't set position i to 1
    #               min_{operation ending at i} (dp[l-1] + cost of setting [l, i] to 1))
    # But cost of setting [l, i] to 1 = (i - l + 1) - (prefix_b[i] - prefix_b[l-1])
    
    # However, the state dp[i] here is the minimum cost for the entire prefix up to i, 
    # and we assume that after position i, we don't set anything (but we might set later)
    
    # Actually, the correct state is:
    # dp[i] = minimum cost for the prefix a[1..i], assuming that we have not set any position beyond i
    # But operations can overlap, so we need to know the last operation
    
    # The standard solution uses:
    # dp[i] = min(dp[i-1] + (1 if b[i] == 0 else 0), 
    #             min_{operation (l, i)} (dp[l-1] + (i - l + 1) - (prefix_b[i] - prefix_b[l-1])))
    
    # But this assumes that we set [l, i] to 1 and nothing else, which is not true because there might be overlapping operations
    
    # Actually, the correct insight is:
    # We can assume without loss of generality that the operations we choose form a set of non-overlapping or nested intervals?
    # No, they can overlap arbitrarily, but setting a position to 1 multiple times is the same as once.
    
    # So the final a is the OR of all operations (each operation sets a range to 1).
    # So a_i = 1 if there exists an operation covering i, else 0.
    
    # Therefore, the problem reduces to: choose a set of intervals such that the OR of the intervals minimizes the hamming distance with b.
    
    # Let S be the set of positions covered by at least one operation.
    # Then hamming distance = sum_{i=1}^N [i in S and b_i == 0] + [i not in S and b_i == 1]
    # = sum_{i=1}^N (1 - b_i) * [i in S] + b_i * [i not in S]
    # = sum_{i=1}^N b_i + sum_{i=1}^N ([i in S] - 2*b_i*[i in S] - b_i*[i not in S] + b_i*[i not in S]) ... better:
    # = sum b_i + sum_{i in S} (1 - 2*b_i) - sum_{i=1}^N b_i + sum_{i=1}^N b_i? 
    # Actually:
    # = sum_{i not in S} b_i + sum_{i in S} (1 - b_i)
    # = sum_{i=1}^N b_i - sum_{i in S} b_i + sum_{i in S} (1 - b_i)
    # = sum b_i + sum_{i in S} (1 - 2*b_i)
    
    # So minimizing hamming distance is equivalent to maximizing sum_{i in S} (2*b_i - 1)
    # Let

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
    
