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
    [MASK]
 
    if x <= 0:
        return ans
 

    x -= 1
    ans += 1
 

    # ... 

    x -= 1
    if x <= 0:
        return ans
 

    return ans


 

def resolve():

    # ... 

    # 数値取得サンプル
    #   1行N項目 x, y = map(int, input().split())
    #   N行N項目 x = [list(map(int, input().split())) for i in range(n)]
 

    # 文字取得サンプル
    #   1行1項目 x = input()
 

    # ... 

    # レベル0はパティ1のみ(漸化式の初期値設定)
    burger_cnt_list.append(1)
    patty_cnt_list.append(1)
    # 全レベルの バン + パティ数とパティ数を取得
    for i in range(1, 51, 1):
        burger_cnt_list.append(3 + burger_cnt_list[i - 1] * 2)
        patty_cnt_list.append(1 + patty_cnt_list[i - 1] * 2)
 
    print(rec(n, x))
 


# テストクラス

# ... 






    def test_input_3(self):
        test_input = """50 4321098765432109"""
        output = """2160549382716056"""
        self.assertIO(test_input, output)

    # 自作テストパターンのひな形(利用時は「tes_t」のアンダーバーを削除すること

# ... 