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
      

      
    if x <= 0:
        return ans

    # 対象レベル-1を食べる
    [MASK]

    if x <= 0:
        return ans

      
      

    if x <= 0:
        return ans

    # 対象レベル-1を食べる
    if n == 0:
          
          
    elif burger_cnt_list[n - 1] <= x:
        # 全部食べる場合
            
            
    else:
        # 一部しか食べない場合は再帰
             

      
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

        input()

    # レベル0はパティ1のみ(漸化式の初期値設定)
    burger_cnt_list.append(1)
    patty_cnt_list.append(1)
    # 全レベルの バン + パティ数とパティ数を取得
    for i in range(1, 51, 1):
        burger_cnt_list.append(      )
        patty_cnt_list.append(      )

    print(rec(n, x))


# テストクラス
class TestClass(unittest.TestCase):
    def assertIO(self, assert_input, output):
            
            
        resolve()
        sys.stdout.seek(0)
          sys.stdout.read()
            
        self.assertEqual(out, output)

    def test_input_1(self):
           
          
        self.assertIO(test_input, output)

    def test_input_2(self):
           
          
        self.assertIO(test_input, output)

    def test_input_3(self):
           
          
        self.assertIO(test_input, output)

    # 自作テストパターンのひな形(利用時は「tes_t」のアンダーバーを削除すること
    def tes_t_1original_1(self):
          
          
        self.assertIO(test_input, output)


# 実装orテストの呼び出し
if __name__ == "__main__":
    if os.environ.get("USERNAME") is None:
        # AtCoder提出時の場合
        resolve()

    else:
        # 自PCの場合
        unittest.main()