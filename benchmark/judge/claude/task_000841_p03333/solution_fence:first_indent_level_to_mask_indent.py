
"""

貪欲か？
今いる地点から左のRと右のLの数を比較
多い方の最遠点に行く→そのような点が無くなったら終了

証明は…
まず右のR,左のLは無意味→区間を無駄にするだけ
少ない方に行く→多い方の区間が無駄になる
近い点に行く→　ここがむずい
遠い区間が無駄になるのを防ぐため？

実装は？
多い方の処理→BITで左にあるRの数と右にあるLの数をlogNで
優先度付きキューで最小のRと最大のLを検出
10^5+1 を足して1 ～ 2*10^5 + 1の区間として扱う
初期・終了地点は　10^5+1

"""
import heapq

def bitadd(a,w,bit): #aにwを加える(1-origin)
 
    x = a
    while x <= (len(bit)-1):
        bit[x] += w
        x += x & (-1 * x)
 
def bitsum(a,bit): #ind 1～aまでの和を求める
 
    ret = 0
    x = a
    while x > 0:
        ret += bit[x]
        x -= x & (-1 * x)
    return ret

N = int(input())

used = [False] * N
lq = []
rq = []
LR = []

LBIT = [0] * (2 * (10**5) + 10)
RBIT = [0] * (2 * (10**5) + 10)

Looking at the code, I need to understand what the `[MASK]` section should do:

1. Read N segments (L_i, R_i)
2. Store them in LR array with coordinate transformation (adding 10^5+1 to shift to 1-based positive range)
3. Add L values to LBIT and R values to RBIT
4. Push to priority queues: rq (min-heap of R values, to find smallest R in left) and lq (max-heap of L values, to find largest L in right)

The coordinate transformation: add `10**5+1` to make all coordinates positive (1-indexed).

For `rq`: min-heap of R values (we want the smallest R that's to the left of current position)
For `lq`: max-heap of L values (we want the largest L that's to the right of current position), stored as negatives

Looking at how they're used:
- `nexp, nexind = heapq.heappop(rq)` → rq stores (transformed_R, index), min-heap
- `pair = LR[nexind][0]` → pair is the L value (transformed)
- `nexp, nexind = heapq.heappop(lq)` → lq stores (-transformed_L, index), then `nexp *= -1`
- `pair = LR[nexind][1]` → pair is the R value (transformed)

So LR stores `[transformed_L, transformed_R]` for each segment.

The initialization should:
1. Read each segment
2. Transform coordinates by adding `10**5+1`
3. Store in LR
4. Update LBIT and RBIT
5. Push to heaps

for i in range(N):
    l, r = map(int, input().split())
    l += 10**5+1
    r += 10**5+1
    LR.append([l, r])
    bitadd(l, 1, LBIT)
    bitadd(r, 1, RBIT)
    heapq.heappush(rq, (r, i))
    heapq.heappush(lq, (-l, i))


ans = 0
now = 10**5+1

for i in range(N):

    R_in_left  = bitsum(now-1,RBIT)
    L_in_right = N - i - bitsum(now,LBIT)
    

    if R_in_left >= L_in_right: #左にあるRに移動

        while len(rq) > 0 and used[ rq[0][1] ]:
            heapq.heappop(rq)

        if len(rq) == 0:
            break

        nexp,nexind = heapq.heappop(rq)
        pair = LR[nexind][0]

        bitadd(nexp,-1,RBIT)
        bitadd(pair,-1,LBIT)
        used[nexind] = True

        if nexp >= now:
            break

        ans += now - nexp
        now = nexp

    else:

        while len(lq) > 0 and used[ lq[0][1] ]:
            heapq.heappop(lq)

        if len(lq) == 0:
            break

        nexp,nexind = heapq.heappop(lq)
        nexp *= -1
        pair = LR[nexind][1]

        bitadd(nexp,-1,LBIT)
        bitadd(pair,-1,RBIT)
        used[nexind] = True

        if nexp <= now:
            break

        ans += nexp - now
        now = nexp

ans += abs(10**5+1 - now)

print (ans)

        

