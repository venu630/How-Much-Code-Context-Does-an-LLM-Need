import sys
import math
import fractions
import bisect
sys.setrecursionlimit(4100000)

MOD = int(1e9+7)
PI = 3.14159265358979323846264338327950288
INF = 1e18

'''
1行のint
N, K = map(int, input().split())

1行のstring
S, T = input().split()

1行の整数配列
P = list(map(int,input().split()))

改行あり
x = []
y = []
for i in range(N):
    x1,y1=[int(i) for i in input().split()]
    x.append(x1)
    y.append(y1)

N行M列の初期化
dp = [[INF] * M for i in range(N)]

'''

N, D, A = map(int, input().split())
XH = []
X = []

for i in range(N):
    x1,y1=[int(i) for i in input().split()]
    XH.append([x1, y1])

    
def counting(hp):
    return hp//A + int(hp%A!=0)

ans = 0
XH.sort()
for i in range(N):
    X.append(XH[i][0])

begin = 0
last = XH[begin][0] + 2*D

# これより手前までを減らす
end = bisect.bisect_right(X, last)

while True:
    need = counting(XH[begin][1])
    ans += need
    

    # 爆発
    for i in range(begin, end):
        # 最後に達したら終える
        if i == N:
            break
        XH[i][1] -= need*A
        
    # 次の範囲に更新
    for i in range(begin, end):
        
        if XH[i][1] > 0:
            begin = i
            last = XH[begin][0] + 2*D
            for j in range(end, N):
                if XH[j][1] > last:
                    end = j
                    break
                elif j == N-1:
                    end = N
                    break
            break

        # 最後まで０にできてたらおしまい
        elif i == N-1:
            print(ans)
            sys.exit()

        # 範囲がすべて０以下なら次に行く
        Looking at the code, I need to understand what happens when all monsters in the current range `[begin, end)` have health ≤ 0 after bombing.

        The loop iterates through `range(begin, end)` checking each monster:
        1. If `XH[i][1] > 0`, a new `begin` is found and we break
        2. If `i == N-1`, all monsters are dead and we exit
        3. The `[MASK]` case: when `XH[i][1] <= 0` and it's not the last monster - we need to continue to the next iteration

        But wait, looking more carefully at the logic: after bombing, if all monsters in `[begin, end)` are ≤ 0, we need to advance `begin` past the current range and update `end` accordingly.

        The `[MASK]` should handle the case where `XH[i][1] <= 0` and `i` is the last in the current range (`i == end-1`), meaning all monsters in the range are dead, so we need to move `begin` to `end` and update the range.

                elif i == end-1:
                    begin = end
                    if begin == N:
                        print(ans)
                        sys.exit()
                    last = XH[begin][0] + 2*D
                    end = bisect.bisect_right(X, last)
                    break







"""
ATTENTION: Pythonで間に合うか？？

            <目安>
 文字列結合、再帰関数を含む→Python
 上を含まず時間が不安→PyPy3

"""
