# ... 











def lcm(a, b):
    # 最小公倍数
    g = gcd(a, b)
    return a * b // g


N = read_a_int()
S = read()[:-1]
# 3文字選んで全部違う文字かつ、同じ分離れてるものじゃない
# 全通り-同じ分離れてる通り

# 全通り→sum_i i文字
# i文字目は何通りできるか？→(i:]文字の中でi文字目と違う文字の数nに対してnC2

# 同じ分離れている通り(削除する分)はどうやって数えるか？
# →O(n^2)かけてスライドさせて見てみるか...
# n_diff = []  # i文字目と違う文字が何文字あるか
n_r = S.count('R')
n_g = S.count('G')
n_b = S.count('B')
tmp = {'R': n_r,
       'G': n_g,
       'B': n_b}
total = 0
for s in S:
    tmp[s] -= 1
    if s == 'R':
        n_diff = tmp['G'] * tmp['B']
    elif s == 'G':
        n_diff = tmp['R'] * tmp['B']
    if s == 'B':
        n_diff = tmp['G'] * tmp['R']
    total += n_diff


# O(nn)かけて条件を満たさない個数を探す
# 条件がないときに違う組み合わせの通りの数はわかっている
# 条件を満たしてしまうときは？組み合わせの中で
rem = 0
[MASK]

print(total - rem)
# print(total, rem)