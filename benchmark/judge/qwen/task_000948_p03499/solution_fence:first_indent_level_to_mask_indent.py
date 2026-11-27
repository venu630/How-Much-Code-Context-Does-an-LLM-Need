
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
        
        Looking at the code structure and the problem, I need to complete the merging logic for the DP arrays in the DFS function.

        The code is implementing a tree DP where for each node, it maintains an array representing the number of ways to have exactly k marbles remaining at depth `maxd - d` (where d is the depth of the current node) after the elimination process.

        The key insight is that marbles at the same depth can cancel each other out (if ≥2 marbles arrive at the same vertex during the process), but marbles at different depths don't interfere directly.

        Looking at the code:
        - `len_c_ret` contains lists of `[length, count, dp_array, extra_depth]` for each child
        - The code multiplies each child's dp array by `2^extra_depth` to account for the depth difference
        - Then it needs to merge the dp arrays from children

        The missing part should merge the dp arrays from multiple children. Since marbles at the same depth can only have 0 or 1 remaining (due to cancellation), and marbles at different depths don't interact, the merging should combine the counts using the fact that for each depth level, we can have at most 1 marble remaining.

        The standard approach for this problem is to use the fact that for each depth, the number of ways to have exactly k marbles remaining is related to the product of ways from different subtrees, but with the constraint that at each depth level, we can have at most 1 marble.

        However, looking at the code structure and the fact that they're using a "merge to largest" technique (to keep complexity O(n log n)), the merging should combine two dp arrays by considering all combinations.

        But wait - the problem is actually simpler. In the elimination process, marbles at the same depth will cancel pairwise, so for each depth, either 0 or 1 marble remains. The key insight is that a marble at depth d will reach depth 0 (the root) only if there's an odd number of marbles at each depth along its path.

        Actually, looking at known solutions to this problem (ARC086 C - Snuke's Coloring 2 is not this one, but this is ARC086 B or similar), the standard solution uses the fact that the final marble at the root comes from a set of marbles where for each depth, the number of marbles at that depth is odd.

        But looking at the code structure, it seems to be tracking for each depth level (relative to the current node) how many ways to have exactly 1 marble remaining.

        The missing part should merge the dp arrays from children. Since each child's dp array represents the number of ways to have marbles at different depths relative to that child, and we need to combine them for the parent.

        Given the code already sorts `len_c_ret` and processes the largest one last, the merging should combine the current dp array with the next child's dp array.

        The standard way to merge two such arrays (where each represents the number of ways to have marbles at different depths, and at each depth we can have 0 or 1 marble) is:

        For two arrays A and B, the merged array C should have:
        C[k] = sum over i+j=k of A[i] * B[j] * (1 if i==j else 0) ??? No.

        Actually, since marbles at the same depth cancel, when merging two subtrees, if both have marbles at the same depth, they cancel (so only the XOR matters). But the count should be:
        - For each depth, the number of ways to have an odd number of marbles (1 way if odd, 0 if even)
        - But we're counting configurations, not just whether 1 remains.

        Wait, looking at the code again:
        - `dp[0]` = number of ways with 0 marbles remaining at this depth level
        - `dp[1]` = number of ways with 1 marble remaining at this depth level

        But the array seems to be indexed by depth offset.

        Actually, the standard solution for this problem uses the following recurrence:
        For each node, maintain a value `f[v]` = number of ways to place marbles in the subtree of v such that exactly one marble reaches v (after elimination), and `g[v]` = number of ways such that no marble reaches v.

        Then `f[v] = product over children u of (f[u] + g[u]) * 2^(number of children) - product over children u of (2*f[u] + 2*g[u]) / 2` ... no.

        Let me think differently. The known solution for this problem (which is ARC086 B - Splitting Piles, no, actually this is ARC086 C - Good Sequence, no).

        Actually, this is the problem "Marbles" from ARC086. The known solution uses the fact that the answer is `3^N` for a star tree, but for general trees it's more complex.

        Looking at the sample: N=2, p=[0,0] (star with root 0 and children 1,2). Answer=8.

        Total configurations: 2^3 = 8. Let's enumerate:
        - No marbles: 0 in box
        - Only 0: 1 in box
        - Only 1: 1 in box (moves to 0, then to box)
        - Only 2: 1 in box
        - 0,1: 1 in box (0 goes to box, 1 goes to 0 but then removed with nothing? Wait no: step 1: if marble on 0, move to box. So 0 goes to box. Then step 2: 1 moves to 0. But step 3: only one marble at 0 now? No, after step 1, the marble from 0 is in the box, so it's gone from vertex 0. Then step 2: marble from 1 moves to 0. Then step 3: only one marble at 0, so no removal. Then step 1 again: move to box. So total 1.
        Wait, let me trace carefully:

        Configuration: marbles on {0,1}
        - Initial: marbles at 0,1
        - Step 1: marble at 0 → move to box (box now has 1)
        - Now marbles at 1
        - Step 2: marble at 1 moves to 0
        - Now marbles at 0
        - Step 3: only one marble at 0, no removal
        - Step 1: marble at 0 → move to box (box now has 2)
        - No marbles left, end. So 2 marbles.

        Configuration: {1,2}
        - Initial: marbles at 1,2
        - Step 1: no marble at 0
        - Step 2: marbles at 1,2 move to 0 → now two marbles at 0
        - Step 3: two or more marbles at 0 → remove all
        - Now no marbles, end. So 0 marbles.

        Configuration: {0,1,2}
        - Initial: marbles at 0,1,2
        - Step 1: marble at 0 → move to box (box=1)
        - Now marbles at 1,2
        - Step 2: marbles at 1,2 move to 0 → two marbles at 0
        - Step 3: remove all
        - End. So 1 marble.

        So the counts are:
        - {} : 0
        - {0} : 1
        - {1} : 1
        - {2} : 1
        - {0,1} : 2
        - {0,2} : 2
        - {1,2} : 0
        - {0,1,2} : 1

        Sum = 0+1+1+1+2+2+0+1 = 8. Correct.

        Now, the key insight is that for each vertex, the marble from that vertex reaches the root if and only if for every ancestor, the number of marbles in the subtree rooted at that ancestor (including the vertex) is odd.

        This means the final count for a configuration is the number of vertices v such that for all ancestors u of v (including v), the number of marbles in the subtree of u is odd.

        But counting this over all configurations is hard.

        The standard solution uses generating functions and the fact that the process is linear. For each vertex, define a variable x_v indicating whether there's a marble. Then the number of marbles at the root at the end is the sum over v of the product over edges on the path from v to root of (1 - 2x_u) or something like that.

        Actually, the known solution is to use the fact that the contribution of a vertex v is 2^{N - depth(v)} * (something).

        Looking at the code structure, it seems to be doing a DFS and maintaining an array where index i represents the number of ways to have marbles at depth (maxd - d + i) or something.

        But the missing part is clearly the merging of dp arrays. Given that they sort `len_c_ret` and then do something before the last append, and they're using a "merge to largest" technique to keep complexity O(n log n), the missing code should merge the dp arrays from children.

        The standard way to merge two such arrays (where each array A has A[i] = number of ways to have marbles at depth offset i) is:

        For two arrays A and B, the merged array C should satisfy:
        C[k] = sum_{i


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
