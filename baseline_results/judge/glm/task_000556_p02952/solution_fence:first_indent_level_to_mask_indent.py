# abc136_b.py
# https://atcoder.jp/contests/abc136/tasks/abc136_b

# B - Uneven Numbers /
# 実行時間制限: 2 sec / メモリ制限: 1024 MB
# 配点 : 200点

# 問題文
# 整数 Nが与えられます。N 以下の正の整数のうち、
# (先頭に 0をつけずに十進法で表記したときの) 桁数が奇数であるようなものの個数を求めてください。

# 制約
#     1≤N≤105

# 入力
# 入力は以下の形式で標準入力から与えられる。
# N

# 出力
# N以下の正の整数のうち、桁数が奇数であるようなものの個数を出力せよ。

# 入力例 1
# 11

# 出力例 1
# 9

# 11以下の正の整数のうち、桁数が奇数であるようなものは 1,2,…,9 の 9個です。

# 入力例 2
# 136

# 出力例 2
# 46

# 1,2,…,9に加えて、100,101,…,136 の 37個の数も桁数が奇数です。

# 入力例 3
# 100000

# 出力例 3
# 90909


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
    # values = list(map(int, lines[1].split()))
    # values = list(map(int, lines[2].split()))
    # values = list()
    # for i in range(6):
    #     values.append(int(lines[i]))
    # valueses = list()
    # for i in range(M):
    #     valueses.append(list(map(int, lines[i+1].split())))

    result = 0

    # 1桁
    # 1桁
    # 1桁の数は1から9までの9個
    # ただし、Nが1桁の場合はN個
    if N < 10:
        result = N
    else:
        result = 9
        # 3桁
        # 3桁の数は100から999までの900個
        # ただし、Nが3桁の場合はN-99個
        if N >= 100:
            if N < 1000:
                result += N - 99
            else:
                result += 900
                # 5桁
                # 5桁の数は10000から99999までの90000個
                # ただし、Nが5桁の場合はN-9999個
                if N >= 10000:
                    if N < 100000:
                        result += N - 9999
                    else:
                        result += 90000

    return [result]


# 引数を取得
def get_input_lines(lines_count):
    lines = list()
    for _ in range(lines_count):
        lines.append(input())
    return lines


# テストデータ
def get_testdata(pattern):
    if pattern == 1:
        lines_input = ['11']
        lines_export = [9]
    if pattern == 2:
        lines_input = ['136']
        lines_export = [46]
    if pattern == 3:
        lines_input = ['100000']
        lines_export = [90909]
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
        lines_input = get_input_lines(1)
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
