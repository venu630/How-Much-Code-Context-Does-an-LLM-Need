mod = 10 ** 9 + 7
mod2 = 2 ** 61 + 1
from collections import deque
import heapq
from bisect import bisect_left, insort_left, bisect_right

_NUMINT_ALL = list(range(10))


def main():
    ans = solve()

    if ans is True or ans is False:
        YesNo(ans)
    elif ans is not None:
        print(ans)


def solve():
    N = iip(False)
    S1 = iip()
    S2 = iip()

    cur = 0

    dp = [0 for i in range(N)]

    n = -1
    for i, j in zip(S1, S2):
        n += 1
        if n == 0:
            if i==j:
                dp[n] = 3
            else:
                dp[n] = 6
            cur_i = i
            cur_j = j
            continue

        Looking at this problem, I need to understand what the code is trying to do.

        The problem is about counting the number of ways to transform string S1 into S2 by repeatedly replacing substrings with substrings of the same length from S2.

        Let me analyze the existing code structure:
        - It reads N, S1, S2
        - It initializes a dp array of size N
        - It iterates through each character position
        - For n=0 (first character), it sets dp[0] to 3 if S1[0]==S2[0], else 6
        - Then there's a [MASK] placeholder where the main logic should be

        Let me think about what the dp state represents. Given the pattern:
        - If characters match: dp[0] = 3
        - If characters don't match: dp[0] = 6

        This suggests dp[i] represents the number of ways to transform the prefix S1[0:i+1] into S2[0:i+1].

        For the recurrence, I need to consider:
        1. If S1[i] == S2[i], we can either:
           - Extend previous transformation (do nothing at position i)
           - Start a new substring replacement ending at i
        2. If S1[i] != S2[i], we must have a substring replacement that includes position i

        Looking at the base cases:
        - When characters match: 3 ways
        - When characters don't match: 6 ways

        This suggests that for each position, we might be considering whether the current character is part of a new replacement or continues an existing one.

        Let me think about the possible operations:
        - We can replace any substring with the corresponding substring from S2
        - The key insight is that we need to count the number of ways to partition the transformation into replacement operations

        A common approach for such problems is to use dp where:
        - dp[i] = number of ways to transform S1[0:i] to S2[0:i]
        - We consider the last operation: it could be a replacement of length 1, 2, ..., up to i+1

        But looking at the base case values (3 and 6), let me think differently.

        Actually, this looks like it might be related to counting the number of ways to cover the positions with replacement operations, where each replacement operation covers a contiguous segment.

        For position 0:
        - If S1[0] == S2[0]: We can either not replace (1 way) or replace the single character (2 ways?) → total 3
        - If S1[0] != S2[0]: We must replace, and there are 2 choices for how to replace? → total 6

        Wait, maybe it's about the number of ways to choose the operation boundaries.

        Let me consider a simpler interpretation: dp[i] represents the number of ways to transform the first i+1 characters, and the recurrence involves looking at how many consecutive characters we replace together.

        Given the pattern and the fact that we're iterating through characters, I think the recurrence should be:

        If S1[i] == S2[i]:
        - We can end a replacement at position i (if previous was part of replacement) or start a new segment
        - dp[i] = dp[i-1] * 2 + something

        But looking at the base case: dp[0] = 3 when equal, 6 when not equal.

        Let me think about what 3 and 6 could mean:
        - 3 = 1 + 2 (maybe: no replacement, or replacement of length 1 in 2 ways?)
        - 6 = 3 * 2

        Actually, I recall a similar problem where the answer involves Fibonacci-like sequences with different multipliers based on character equality.

        Let me try to derive the recurrence:

        For position i:
        - If S1[i] == S2[i], we have options:
          1. Continue without replacement at position i (1 way)
          2. Start/continue a replacement that ends at i (2 ways based on previous state)

        - If S1[i] != S2[i], we must have a replacement covering position i.

        Looking at the pattern, I think the recurrence might be:
        - If S1[i] == S2[i]: dp[i] = dp[i-1] * 2 + dp[i-2] * something
        - But we need to handle the case when characters match vs don't match.

        Actually, let me look at the values again:
        - dp[0] = 3 if equal, 6 if not equal
        - For i > 0, we need to compute dp[i]

        A common pattern in such problems is:
        - When characters match: dp[i] = dp[i-1] * 2
        - When characters don't match: dp[i] = dp[i-1] * 3

        But 3*2=6, and 6*

        cur_i = i
        cur_j = j
        dp[n] %= mod


    #print(dp)
    print(dp[-1])


#####################################################ライブラリ集ここから

def kiriage_warizan(a, b):
    return -(-a//b)


def iip(listed=True):  # 数字のinputをlistで受け取る
    d = input().split()
    try:
        ret = [int(i) for i in d]
    except:
        ret = [int(i) if i in _NUMINT_ALL else i for i in d]
        if len(ret) == 1:
            return ret[0]

    if len(ret) == 1 and not listed:
        return ret[0]
    return ret

def iipt(l, listed=False, num_only=True):  # 縦向きに並んでいるデータをリストに落とし込む(iip利用)
    ret = []
    for i in range(l):
        ret.append(iip(listed=listed))
    return ret


def saidai_kouyakusuu(A):  # 最大公約数
    l = len(A)
    while True:
        m = min(A)
        mx = max(A)
        if m == mx:
            return m

        for i in range(l):
            if A[i] % m == 0:
                A[i] = m
            else:
                A[i] %= m


def make_graph_edge_flat(N):  # グラフ作成のための辺をリストで返す
    ret = []
    for i in range(N-1):
        a, b, c = iip()
        a -= 1
        b -= 1
        ret[a].append((b, c))
        ret[b].append((a, c))
    return ret


def sort_tuples(l, index):  # タプルのリストを特定のインデックスでソートする
    if isinstance(l, list):
        l.sort(key=lambda x: x[index])
        return l
    else:
        l = list(l)
        return sorted(l, key=lambda x: x[index])


def count_elements(l):  # リストの中身の個数を種類分けして辞書で返す
    d = {}
    for i in l:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    return d


def safeget(l, index, default="exception"):  # listの中身を取り出す時、listからはみ出たり
    if index >= len(l):                      # マイナスインデックスになったりするのを防ぐ
        if default == "exception":
            raise Exception("".join(["safegetに不正な値 ", index, "が渡されました。配列の長さは", len(l), "です"]))
        else:
            return default
    elif index < 0:
        if default == "exception":
            raise Exception("".join(["safegetに不正な値 ", index, "が渡されました。負の値は許可されていません"]))
        else:
            return default
    else:
        return l[index]


def sortstr(s):  # 文字列をソートする
    return "".join(sorted(s))


def iip_ord(startcode="a"):  # 文字列を数字の列に変換する(数字と文字は1:1対応)
    if isinstance(startcode, str):
        startcode = ord(startcode)
    return [ord(i) - startcode for i in input()]


def YesNo(s):  # TrueFalseや1, 0をYesNoに変換する
    if s:
        print("Yes")
    else:
        print("No")


def fprint(s):  # リストを平たくしてprintする(二次元リストを見やすくしたりとか)
    for i in s:
        print(i)


def bitall(N):  # ビット全探索用のインデックスを出力
    ret = []
    for i in range(2 ** N):
        a = []
        for j in range(N):
            a.append(i % 2)
            i //= 2
        ret.append(a)
    return ret

def split_print_space(s):  # リストの中身をスペース区切りで出力する
    print(" ".join([str(i) for i in s]))


def split_print_enter(s):  # リストの中身を改行区切りで出力する
    print("\n".join([str(i) for i in s]))


def soinsuu_bunkai(n):  # 素因数分解
    ret = []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n //= i
            ret.append(i)
        if i > n:
            break
    if n != 1:
        ret.append(n)
    return ret


def conbination(n, r, mod, test=False):  # nCrをmodを使って計算する
    if n <= 0:
        return 0
    if r == 0:
        return 1
    if r < 0:
        return 0
    if r == 1:
        return n
    ret = 1
    for i in range(n - r + 1, n + 1):
        ret *= i
        ret = ret % mod

    bunbo = 1
    for i in range(1, r + 1):
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
    if test:
        # print(f"{n}C{r} = {ret}")
        pass
    return ret


def inv(n, mod):  #  modnにおける逆元を計算
    return power(n, mod - 2)


def power(n, p, mod_=mod):  # 繰り返し二乗法でn**p % modを計算
    if p == 0:
        return 1
    if p % 2 == 0:
        return (power(n, p // 2, mod_) ** 2) % mod_
    if p % 2 == 1:
        return (n * power(n, p - 1, mod_)) % mod_


def nibutan_func(func, target, left, right, side="left"): # 関数を二分探索
    l = left
    r = right
    while r-l > 1:
        x = (l+r)//2
        if func(x) == target:
            return x
        elif func(x) > target:
            r = x
        else:
            l = x

    if side == "left" or func(x) == target:
        return l
    else:
        return r


def nibutan_list(list_, target, side="left"):  # リストを二分探索
    if not isinstance(list_, list):
        list_ = list(list_)

    l = 0
    r = len(list_)
    while r-l > 1:
        x = (l+r)//2
        if list_[x] == target:
            return x
        elif list_[x] > target:
            r = x
        else:
            l = x

    if side == "left" or list_[x] == target:
        return l
    else:
        return r

if __name__ == "__main__":
    main()
