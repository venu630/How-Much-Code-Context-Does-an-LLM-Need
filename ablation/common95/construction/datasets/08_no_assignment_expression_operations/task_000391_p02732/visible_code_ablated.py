import sys
sys.setrecursionlimit(4100000)

import math

import logging

logging.basicConfig(level=logging.DEBUG)

logger = logging.getLogger(__name__)

from collections import Counter


def resolve():
    # S = [x for x in sys.stdin.readline().split()][0]  # 文字列 一つ
          sys.stdin.readline()  # int 一つ
    # N, D = [int(x) for x in sys.stdin.readline().split()]  # 複数int
          sys.stdin.readline()  # 複数int

    # grid = [list(sys.stdin.readline().split()[0]) for _ in range(N)]  # 文字列grid
    # v_list = [int(sys.stdin.readline().split()[0]) for _ in range(N)]
    # grid = [[int(x) for x in sys.stdin.readline().split()]
    #         for _ in range(N)]  # int grid

    logger.debug('{}'.format([]))

    def cmb(n, r, mod):
        if (r < 0 or r > n):
            return 0
             
        return g1[n] * g2[r] * g2[n - r] % mod

          #出力の制限
         # 元テーブル
         #逆元テーブル
         #逆元テーブル計算用テーブル

    for i in range(2, N + 1):
        g1.append(    )
        inverse.append(        )
        g2.append(    )

      

      
    [MASK]


if __name__ == "__main__":
    resolve()

# AtCoder Unit Test で自動生成できる, 最後のunittest.main は消す
# python -m unittest template/template.py で実行できる
# pypy3 -m unittest template/template.py で実行できる

import sys
from io import StringIO
import unittest


class TestClass(unittest.TestCase):
    def assertIO(self, input, output):
            
            
        resolve()
        sys.stdout.seek(0)
          sys.stdout.read()
            
        self.assertEqual(out, output)

    def test_入力例_1(self):
          
    
          




        self.assertIO(input, output)

    def test_入力例_2(self):
          
   
          



        self.assertIO(input, output)

    def test_入力例_3(self):
          
    
          




        self.assertIO(input, output)

    def test_入力例_4(self):
          
       
          







        self.assertIO(input, output)