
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
 
      
    while x <= (len(bit)-1):
          
              
 
def bitsum(a,bit): #ind 1～aまでの和を求める
 
      
      
    while x > 0:
          
              
    return ret

N = int(input())

used = [False] * N
lq = []
rq = []
LR = []

LBIT = [0] * (2 * (10**5) + 10)
RBIT = [0] * (2 * (10**5) + 10)

[MASK]


ans = 0
now = 10**5+1

for i in range(N):

       
          
    

    if R_in_left >= L_in_right: #左にあるRに移動

        while len(rq) > 0 and used[ rq[0][1] ]:
            heapq.heappop(rq)

        if len(rq) == 0:
            break

          
          

        bitadd(nexp,,RBIT)
        bitadd(pair,,LBIT)
          

        if nexp >= now:
            break

            
          

    else:

        while len(lq) > 0 and used[ lq[0][1] ]:
            heapq.heappop(lq)

        if len(lq) == 0:
            break

          
          
          

        bitadd(nexp,,LBIT)
        bitadd(pair,,RBIT)
          

        if nexp <= now:
            break

            
          

ans += abs(10**5+1 - now)

print (ans)