import sys
from io import StringIO
import unittest

not_max = {}
max = {}
cnt = 0
arrived_list = []
roots = []
h =[]

def dfs(now_tenboudai):
    global arrived_list
    global cnt
    global h
    global not_max
    global max
    for root in roots:

        if root in arrived_list:
            continue

        if root[0]-1 is now_tenboudai or root[1]-1 is now_tenboudai:
            arrived_list.append(root)

            if root[0]-1 is now_tenboudai:
                target = root[1]-1
            else:
                target = root[0]-1

            # 自分より高いなら再帰的調査
            if h[now_tenboudai] < h[target]:
                not_max[now_tenboudai] = 1
                dfs(target)

            # 自分より低いならフラグだけ立てる
            else:
                not_max[target] = 1

    if now_tenboudai not in not_max.keys():
        max[now_tenboudai] = 1
    return


def resolve():
    global roots
    global cnt
    global h
    global max

    n, m = map(int, input().split())

    h = list(map(int, input().split()))

    roots = [list(map(int , input().split())) for i in range(m)]

    # ここできれいにソート。
    for i in roots:
        i.sort()
    roots.sort(key=lambda xx: [xx[1], xx[0]])

    cnt = 0
    # i = 展望台の添え字
    for i in range(n):
        dfs(i)


    print(len(max))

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
        input = """4 3
1 2 3 4
3 1
2 3
2 4"""
        output = """2"""
        self.assertIO(input, output)
    def test_入力例_2(self):
        input = """6 5
8 6 9 1 2 1
1 3
4 2
4 3
4 6
4 6"""
        output = """3"""
        self.assertIO(input, output)

if __name__ == "__main__":
    # unittest.main()
    resolve()
