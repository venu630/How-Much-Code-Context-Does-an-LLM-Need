import sys

read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

def simulation(words, x, y):
    N = 200_000
    Q = 200_000
    assert len(words) <= Q
    
    A = [0] * N
    A[0], A[1] = x, y
    for w in words:
        if w.startswith('+'):
            i, j, k = map(int, w[2:].split())
            assert 0 <= i < N
            assert 0 <= j < N
            assert 0 <= k < N
            A[k] = A[i] + A[j]
        elif w.startswith('<'):
            i, j, k = map(int, w[2:].split())
            assert 0 <= i < N
            assert 0 <= j < N
            assert 0 <= k < N
            A[k] = 1 * (A[i] < A[j])
        else:
            raise ValueError
    return A

def main():
    S = []

    def ADD(i, j, k):
        S.append(f'+ {i} {j} {k}')

    def LT(i, j, k):
        S.append(f'< {i} {j} {k}')

    # A[0] = 0 のときはとりあえずあまり考えない
    ONE = 100
    LT(2, 0, ONE)

    POW = 200
    # A[POW + i] に 2^i を入れる
    ADD(2, ONE, POW)
    for n in range(1, 62):
        ADD(POW + n - 1, POW + n - 1, POW + n)

    TMP = 19000

    # binary_expression
    def binary_expression(pos, i):
        x_pos = TMP  # A[i] 以下の今まで見た 2 べきの和を管理する
        y_pos = TMP + 1  # x + 2^k
        a_plus_one = TMP + 2
        # z_pos = TMP + 2  # 2べきを育てるフリースペース
        # 0 初期化
        ADD(2, 2, x_pos)
        ADD(2, 2, y_pos)
        ADD(i, ONE, a_plus_one)
        for k in range(62):
            # Check if x_pos + 2^k <= A[i], i.e., x_pos + 2^k < A[i] + 1
            ADD(x_pos, POW + k, y_pos)  # y_pos = x_pos + 2^k
            LT(y_pos, a_plus_one, TMP + 3)  # TMP+3 = 1 if x_pos + 2^k < A[i] + 1
            # Store the bit
            ADD(TMP + 3, 2, pos + k)  # Actually store 0 or 1
            # If bit is 1, add 2^k to x_pos
            ADD(x_pos, TMP + 3, TMP + 4)  # TMP+4 = x_pos + bit
            ADD(TMP + 4, POW + k, x_pos)  # x_pos = x_pos + bit * 2^k

    A_BIN = 500
    B_BIN = 600
    binary_expression(A_BIN, 0)
    binary_expression(B_BIN, 1)
    for i in range(30):
        for j in range(30):
            # 初期化
            ADD(3, 3, TMP)
            # 2^i, 2^j が両方存在するときに 1 を作る
            x_pos = TMP
            ADD(A_BIN + i, B_BIN + j, TMP + 1)  # 両立するときにのみ 2
            LT(ONE, TMP + 1, x_pos)
            # 2^{i+j} をかける
            for _ in range(i + j):
                ADD(x_pos, x_pos, x_pos)
            # 2^{i+j} ができた
            ADD(x_pos, 2, 2)
    return S

S = main()

"""
for a in range(11):
    for b in range(11):
        assert a * b == simulation(S, a, b)[2]
"""

print(len(S))
print('\n'.join(S))
