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

        if root[0] == now_tenboudai + 1:
            next_tenboudai = root[1] - 1
        elif root[1] == now_tenboudai + 1:
            next_tenboudai = root[0] - 1
        else:
            continue
            
        if h[next_tenboudai] >= h[now_tenboudai]:
            not_max[now_tenboudai] = 1
            if next_tenboudai not in not_max.keys():
                not_max[next_tenboudai] = 1
        else:
            if next_tenboudai not in arrived_list:
                arrived_list.append(next_tenboudai)
                dfs(next_tenboudai)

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
