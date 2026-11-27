import sys
from io import StringIO
import unittest
import os

# 再帰処理上限(dfs作成時に設定するのが面倒なので限度近い値を組み込む)
sys.setrecursionlimit(999999999)

burger_cnt_list = []
patty_cnt_list = []


# 実装を行う関数
def rec(n, x) -> int:
    global burger_cnt_list
    global patty_cnt_list
    ans = 0

    x -= 1
    if x <= 0:
        return ans

    # 対象レベル-1を食べる
    # 対象レベル-1を食べる
    if n == 0:
        x == 0
        ans += 1
    elif burger_cnt_list[n - 1] <= x:
        # 全部食べる場合
        ans += patty_cnt_list[n - 1]
        x -= burger_cnt_list[n - 1]
    else:
        # 一部しか食べない場合は再帰
        ans += rec(n - 1, x)

    if x <= 0:
        return ans

    x -= 1
    ans += 1

    if x <= 0:
        return ans

    # 対象レベル-1を食べる
    if n == 0:
        x == 0
        ans += 1
    elif burger_cnt_list[n - 1] <= x:
        # 全部食べる場合
        ans += patty_cnt_list[n - 1]
        x -= burger_cnt_list[n - 1]
    else:
        # 一部しか食べない場合は再帰
        ans += rec(n - 1, x)

    x -= 1
    if x <= 0:
        return ans

    return ans


def resolve():
    global burger_cnt_list
    global patty_cnt_list

    # 数値取得サンプル
    #   1行N項目 x, y = map(int, input().split())
    #   N行N項目 x = [list(map(int, input().split())) for i in range(n)]

    # 文字取得サンプル
    #   1行1項目 x = input()

    n, x = map(int, input().split())

    # レベル0はパティ1のみ(漸化式の初期値設定)
    burger_cnt_list.append(1)
    patty_cnt_list.append(1)
    # 全レベルの バン + パティ数とパティ数を取得
    for i in range(1, 51, 1):
        burger_cnt_list.append(3 + burger_cnt_list[i - 1] * 2)
        patty_cnt_list.append(1 + patty_cnt_list[i - 1] * 2)

    print(rec(n, x))


# テストクラス
class TestClass(unittest.TestCase):
    def assertIO(self, assert_input, output):
        stdout, sat_in = sys.stdout, sys.stdin
        sys.stdout, sys.stdin = StringIO(), StringIO(assert_input)
        resolve()
        sys.stdout.seek(0)
        out = sys.stdout.read()[:-1]
        sys.stdout, sys.stdin = stdout, sat_in
        self.assertEqual(out, output)

    def test_input_1(self):
        test_input = """2 7"""
        output = """4"""
        self.assertIO(test_input, output)

    def test_input_2(self):
        test_input = """1 1"""
        output = """0"""
        self.assertIO(test_input, output)

    def test_input_3(self):
        test_input = """50 4321098765432109"""
        output = """2160549382716056"""
        self.assertIO(test_input, output)

    # 自作テストパターンのひな形(利用時は「tes_t」のアンダーバーを削除すること
    def tes_t_1original_1(self):
        test_input = """データ"""
        output = """データ"""
        self.assertIO(test_input, output)


# 実装orテストの呼び出し
if __name__ == "__main__":
    if os.environ.get("USERNAME") is None:
        # AtCoder提出時の場合
        resolve()

    else:
        # 自PCの場合
        unittest.main()
