# abc139_c.py
# https://atcoder.jp/contests/abc139/tasks/abc139_c

# C - Lower /
# 実行時間制限: 2 sec / メモリ制限: 1024 MB
# 配点 : 300点

# 問題文
# 左右一列に N個のマスが並んでいます。
# 左から i番目のマスの高さは Hiです。
# あなたは好きなマスに降り立ち、右隣のマスの高さが今居るマスの高さ以下である限り右隣のマスへ移動し続けます。
# 最大で何回移動できるでしょうか。

# 制約
#     入力は全て整数である。
#     1≤N≤105
#     1≤Hi≤109

# 入力
# 入力は以下の形式で標準入力から与えられる。
# N
# H1 H2 ... HN

# 出力
# 移動できる回数の最大値を出力せよ。

# 入力例 1
# 5
# 10 4 8 7 3

# 出力例 1
# 2

# 左から 3番目のマスに降り立つと、右に 2回移動できます。

# 入力例 2
# 7
# 4 4 5 6 6 5 5

# 出力例 2
# 3

# 左から 4番目のマスに降り立つと、右に 3回移動できます。

# 入力例 3
# 4
# 1 2 3 4

# 出力例 3
# 0


global FLAG_LOG
FLAG_LOG = False


def log(value):
    # FLAG_LOG = True
    # FLAG_LOG = False
    if FLAG_LOG:
        print(str(value))


def calculation(lines):
    # S = lines[0]
    N = int(lines[0])
    # X, A = list(map(int, lines[0].split()))
    values = list(map(int, lines[1].split()))
    # values = list(map(int, lines[2].split()))
    # values = list()
    # for i in range(6):
    #     values.append(int(lines[i]))
    # valueses = list()
    # for i in range(M):
    #     valueses.append(list(map(int, lines[i+1].split())))

    ma = 0
    for n in range(N - 1):
        result = 0
        steps_in_loop = 0
        for i in range(n, N - 1):
            if values[i] >= values[i + 1]:
                steps_in_loop += 1
                if not ma < steps_in_loop:
                    ma = steps_in_loop
            else:
                steps_in_loop = -999
    return [ma]


# 引数を取得
def get_input_lines(lines_count):
    lines = list()
    for _ in range(lines_count):
        lines.append(input())
    return lines


# テストデータ
def get_testdata(pattern):
    if pattern == 1:
        lines_input = ['5', '10 4 8 7 3']
        lines_export = [2]
    if pattern == 2:
        lines_input = ['7', '4 4 5 6 6 5 5']
        lines_export = [3]
    if pattern == 3:
        lines_input = ['4', '1 2 3 4']
        lines_export = [0]
    return lines_input, lines_export


# 動作モード判別
def get_mode():
    import sys
    args = sys.argv
    global FLAG_LOG
    if len(args) == 1:
        mode = 0
        FLAG_LOG = False
    else:
        mode = int(args[1])
        FLAG_LOG = True
    return mode


# 主処理
def main():
    import time
    started = time.time()
    mode = get_mode()
    if mode == 0:
        lines_input = get_input_lines(2)
    else:
        lines_input, lines_export = get_testdata(mode)

    lines_result = calculation(lines_input)

    for line_result in lines_result:
        print(line_result)

    # if mode > 0:
    #     print(f'lines_input=[{lines_input}]')
    #     print(f'lines_export=[{lines_export}]')
    #     print(f'lines_result=[{lines_result}]')
    #     if lines_result == lines_export:
    #         print('OK')
    #     else:
    #         print('NG')
    # finished = time.time()
    # duration = finished - started
    # print(f'duration=[{duration}]')


# 起動処理
if __name__ == '__main__':
    main()
