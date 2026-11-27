import sys
from io import StringIO
import unittest

# 二部グラフのマッチングに関する参考ページ
# https://ikatakos.com/pot/programming_algorithm/graph_theory/bipartite_matching

graphs = []


def dfs(now, visited, matches):

    # 辺を網羅していく
    for next in graphs[now]:

        # 到達済みの点の場合、何もせず終了
        if str(next) in visited:
            continue

        # 到達フラグを立てる
        visited.append(str(next))

        dfs(next, visited, matches)

        # 自点と次点が繋がっている場合
        if matches[now] == next:
            # 次点の先にどこにも繋がっていない点が存在する場合
               
            for next2 in graphs[next]:
                if matches[next2] == -1:
                      
                    break
            # 自点の前にどこにも繋がっていない点が存在する場合
            for before in graphs[now]:
                if matches[before] == -1:
                      
                    break

            # 増幅路を発見
            [MASK]

        # 自点と次点がどこにもつながっていない場合
        if matches[now] == matches[next] == -1:
            # 次点と自点をマッチングする
              
              
            return

    return False


def resolve():
    global graphs
    # ★get input
      input()

          input()    
          input()    

    # 2部グラフ作成(各点が、どの点とマッチングできるか、という組み合わせを格納したリストを作成する。
    # この形に直さずに再帰処理を作ると、実装が非常に大変になるため。
            
    # 赤と青がマッチングする組み合わせを検索
    for i, red in enumerate(reds):
        for j, blue in enumerate(blues):
            # マッチングする場合、情報をグラフに追加。
            if red[0] < blue[0] and red[1] < blue[1]:
                graphs[i].append(  )  # 赤点の情報
                graphs[  ].append(i)  # 青点の情報

    # どの点をペアにしたか保持する変数
          
    # どの赤点->青点の組み合わせを調査済みか保持する変数
      

    for now in range(n*2):
        dfs(now, visited, matches)

               
    print(int(ans))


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

    def test_入力例_5(self):
          
 
 
 
 
 
 
 
 
 
 
          
        self.assertIO(input, output)


if __name__ == "__main__":
    # unittest.main()
    resolve()