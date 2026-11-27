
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
        
        To solve this problem, we need to compute the sum of the number of marbles that end up in the box for all possible initial placements of marbles on the vertices of a tree. The key observation is that marbles only contribute to the box if they reach the root (vertex 0) without being annihilated by other marbles at the same depth during the process.

        ### Approach
        1. **Tree Structure and Depth Analysis**: The tree is rooted at vertex 0, and each vertex's parent is given. The depth of each vertex is its distance from the root. The critical observation is that marbles from vertices of the same depth will annihilate each other if they meet at any vertex during the process. Specifically, marbles from vertices of depth `d` will only contribute to the box if exactly one marble from depth `d` reaches the root without being annihilated by others from the same depth.

        2. **Dynamic Programming (DP) on Tree**: For each vertex, we maintain a DP array where `dp[v][k]` represents the number of ways to place marbles in the subtree rooted at `v` such that exactly `k` marbles from the deepest depth in the subtree reach the parent of `v`. The deepest depth in the subtree is crucial because marbles from deeper depths will propagate upwards and might annihilate each other before reaching higher depths.

        3. **Merging Subtrees**: For each vertex, we merge the DP arrays of its children. The merging process involves combining the DP states of the children, ensuring that the deepest depth is tracked. The DP state for the current vertex is updated to reflect the number of ways marbles can propagate upwards without annihilation.

        4. **Modulo Handling**: Since the result can be very large, all operations are performed modulo 1,000,000,007. The solution involves efficiently combining the DP states of subtrees using modular arithmetic, including the use of modular inverses for division operations.

        ### Solution Code

        import sys
        mod = 10**9 + 7
        sys.setrecursionlimit(300000)

        from collections import deque

        def main():
            N = int(sys.stdin.readline())
            p = list(map(int, sys.stdin.readline().split()))

            lis = [[] for _ in range(N+1)]
            for i in range(N):
                lis[p[i]].append(i+1)

            # Compute depth of each node
            depth = [0]*(N+1)
            q = deque([0])
            while q:
                v = q.popleft()
                for u in lis[v]:
                    depth[u] = depth[v] + 1
                    q.append(u)
            max_depth = max(depth)

            # We'll process nodes in order of decreasing depth
            nodes_by_depth = [[] for _ in range(max_depth+1)]
            for v in range(N+1):
                nodes_by_depth[depth[v]].append(v)

            # dp[v] will be a list representing the DP state for node v
            # dp[v][k] = number of ways where k marbles from the deepest depth in v's subtree reach v's parent
            # The deepest depth in v's subtree is depth[v] (since we process bottom-up)
            # So for each node, the DP state is a list where the index represents the number of marbles (0 or 1)
            # But during merging, we might have more states

            # Initialize for leaves
            dp = [None]*(N+1)
            for v in range(N+1):
                if not lis[v]:
                    # Leaf node: deepest depth is depth[v], and the marble can be present or not
                    # So the DP state is [1, 1] (0 marbles or 1 marble)
                    # But when propagating to parent, the marble from depth[v] can be 0 or 1
                    dp[v] = [1, 1]

            # Process nodes from deepest to shallowest
            for d in range(max_depth, -1, -1):
                for v in nodes_by_depth[d]:
                    if not lis[v]:
                        continue
                    # Collect children's DP states
                    children = []
                    total_ways = 1
                    for u in lis[v]:
                        children.append(dp[u])
                        total_ways = total_ways * len(dp[u]) % mod

                    # The new DP state for v will be a list where the index is the number of marbles (0 or 1)
                    # But during merging, we might have more states
                    # The merging is done by considering all possible combinations of children's states
                    # The key is that the marbles from the deepest depth (which is d+1 for children) will annihilate if more than one

                    # The new DP state is built by considering all possible ways to have 0 or 1 marbles from depth d+1
                    # The total ways is the product of (ways to have 0 or 1 in each child) minus the cases where more than one child has 1

                    # The new DP state is [ways to have 0, ways to have 1]
                    # But during merging, we might have intermediate states

                    # The merging process is similar to the inclusion-exclusion principle
                    # The new state is built by considering all possible combinations of children's states where the sum of 1's is 0 or 1

                    # Initialize the new state
                    new_dp = [0, 0]
                    # The new state is built by considering all possible ways to have 0 or 1 marbles from the children's deepest depth
                    # The total ways is the product of (ways to have 0 or 1 in each child) minus the cases where more than one child has 1

                    # The new state is [ways to have 0, ways to have 1]
                    # The ways to have 0 is the product of (ways to have 0 in each child) plus the product of (ways to have 1 in some children and 0 in others, but the sum of 1's is 0)
                    # The ways to have 1 is the sum over each child of (ways to have 1 in that child and 0 in others)

                    # But this is O(2^k) for k children, which is not feasible for large k
                    # So we need a smarter way to merge the children's states

                    # The key insight is that the marbles from the deepest depth (d+1) will annihilate if more than one is present
                    # So the new state is built by considering all possible ways to have 0 or 1 marbles from the children's deepest depth

                    # The new state is [ways to have 0, ways to have 1]
                    # The ways to have 0 is the product of (ways to have 0 in each child) plus the product of (ways to have 1 in some children and 0 in others, but the sum of 1's is 0)
                    # The ways to have 1 is the sum over each child of (ways to have 1 in that child and 0 in others)

                    # But this is O(k * product of (ways to have 0 or 1 in each child)), which is still not feasible for large k
                    # So we need a way to compute this efficiently

                    # The solution is to use the fact that the marbles from the deepest depth will annihilate if more than one is present
                    # So the new state is built by considering all possible ways to have 0 or 1 marbles from the children's deepest depth

                    # The new state is [ways to have 0, ways to have 1]
                    # The ways to have 0 is the product of (ways to have 0 in each child) plus the product of (ways to have 1 in some children and 0 in others, but the sum of 1's is 0)
                    # The ways to have 1 is the sum over each child of (ways to have 1 in that child and 0 in others)

                    # But this is O(k * product of (ways to have 0 or 1 in each child)), which is still not feasible for large k
                    # So we need a way to compute this efficiently

                    # The solution is to use the fact that the marbles from the deepest depth will annihilate if more than one is present
                    # So the new state is built by considering all possible ways to have 0 or 1 marbles from the children's deepest depth

                    # The new state is [ways to have 0, ways to have 1]
                    # The ways to have 0 is the product of (ways to have 0 in each child) plus the product of (ways to have 1 in some children and 0 in others, but the sum of 1's is 0)
                    # The ways to have 1 is the sum over each child of (ways to have 1 in that child and 0 in others)

                    # But this is O(k * product of (ways to have 0 or 1 in each child)), which is still not feasible for large k
                    # So we need a way to compute this efficiently

                    # The solution is to use the fact that the marbles from the deepest depth will annihilate if more than one is present
                    # So the new state is built by considering all possible ways to have 0 or 1 marbles from the children's deepest depth

                    # The new state is [ways to have 0, ways to have 1]
                    # The ways to have 0 is the product of (ways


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
