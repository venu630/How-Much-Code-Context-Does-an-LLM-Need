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
            work = [False, False]
            for next2 in graphs[next]:
                if matches[next2] == -1:
                    work[0] = True
                    break
            # 自点の前にどこにも繋がっていない点が存在する場合
            for before in graphs[now]:
                if matches[before] == -1:
                    work[1] = True
                    break

            # 増幅路を発見
            if work[0] and work[1]:
                for next2 in graphs[next]:
                    if matches[next2] == -1:
                        matches[next] = next2
                        matches[next2] = next
                        break
                for before in graphs[now]:
                    if matches[before] == -1:
                        matches[now] = before
                        matches[before] = now
                        break
                return

        # 自点と次点がどこにもつながっていない場合
        if matches[now] == matches[next] == -1:
            # 次点と自点をマッチングする
            matches[now] = next
            matches[next] = now
            return

    return False


def resolve():
    global graphs
    # ★get input
    n = int(input())

    reds = [[int(i) for i in input().split()] for j in range(n)]
    blues = [[int(i) for i in input().split()] for j in range(n)]

    # 2部グラフ作成(各点が、どの点とマッチングできるか、という組み合わせを格納したリストを作成する。
    # この形に直さずに再帰処理を作ると、実装が非常に大変になるため。
    graphs = [[] for i in range(n * 2)]
    # 赤と青がマッチングする組み合わせを検索
    for i, red in enumerate(reds):
        for j, blue in enumerate(blues):
            # マッチングする場合、情報をグラフに追加。
            if red[0] < blue[0] and red[1] < blue[1]:
                graphs[i].append(n + j)  # 赤点の情報
                graphs[n + j].append(i)  # 青点の情報

    # どの点をペアにしたか保持する変数
    matches = [-1 for i in range(n*2)]
    # どの赤点->青点の組み合わせを調査済みか保持する変数
    visited = []

    for now in range(n*2):
        dfs(now, visited, matches)

    ans = [not i == -1 for i in matches].count(True) / 2
    print(int(ans))


class TestClass(unittest.TestCase):
    def assertIO(self, input, output):
        stdout, stdin = sys.stdout, sys.stdin
        sys.stdout, sys.stdin = StringIO(), StringIO(input)
        resolve()
        sys.stdout.seek(0)
        out = sys.stdout.read()[:-1]
        sys.stdout, sys.stdin = stdout, stdin
        self.assertEqual(out, output)

    def test_入力例_1(self):
        input = """3
2 0
3 1
1 3
4 2
0 4
5 5"""
        output = """2"""
        self.assertIO(input, output)

    def test_入力例_2(self):
        input = """3
0 0
1 1
5 2
2 3
3 4
4 5"""
        output = """2"""
        self.assertIO(input, output)

    def test_入力例_3(self):
        input = """2
2 2
3 3
0 0
1 1"""
        output = """0"""
        self.assertIO(input, output)

    def test_入力例_4(self):
        input = """5
0 0
7 3
2 2
4 8
1 6
8 5
6 9
5 4
9 1
3 7"""
        output = """5"""
        self.assertIO(input, output)

    def test_入力例_5(self):
        input = """5
0 0
1 1
5 5
6 6
7 7
2 2
3 3
4 4
8 8
9 9"""
        output = """4"""
        self.assertIO(input, output)


if __name__ == "__main__":
    # unittest.main()
    resolve()
