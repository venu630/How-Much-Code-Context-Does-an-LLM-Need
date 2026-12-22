import sys
from io import StringIO
import unittest


graphs = []


def dfs(now, visited, matches):

    for next in graphs[now]:

        if str(next) in visited:
            continue

        visited.append(str(next))

        dfs(next, visited, matches)

        if matches[now] == next:
            work = [False, False]
            for next2 in graphs[next]:
                if matches[next2] == -1:
                    work[0] = True
                    break
            for before in graphs[now]:
                if matches[before] == -1:
                    work[1] = True
                    break

            [MASK]

        if matches[now] == matches[next] == -1:
            matches[now] = next
            matches[next] = now
            return

    return False


def resolve():
    global graphs
    n = int(input())

    reds = [[int(i) for i in input().split()] for j in range(n)]
    blues = [[int(i) for i in input().split()] for j in range(n)]

    graphs = [[] for i in range(n * 2)]
    for i, red in enumerate(reds):
        for j, blue in enumerate(blues):
            if red[0] < blue[0] and red[1] < blue[1]:
                graphs[i].append(n + j)  
                graphs[n + j].append(i)  

    matches = [-1 for i in range(n*2)]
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
    resolve()