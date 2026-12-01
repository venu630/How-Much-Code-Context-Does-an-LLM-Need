import random
import bisect
import math

option = 0  # 0:PSO 1:CFA 2:CFArank
max_or_min = 0  # 0:minimize 1:maxmize
filewrite = 0  # 1:writefile 2:benchmark
dimension = 2
iter = 1

N = 200  # 粒子の数
T = 2000  # 世代数(ループの回数)


# --------粒　子　群　最　適　化------------------------------

# 評価関数
def criterion(x, x_min, x_max):
    x_br = n - x[0] - x[1]
    z1 = x[0] // ga * gb + x[1] // sa * sb + x_br // ba * bb
    z2 = x[0] // ga * gb + x[1] // sa * sb
    z = -max(z1, z2)
    if x_br < 0 or x[0] < 0 or x[1] < 0:
        z = float("inf")
    return z


# 粒子の位置の更新を行う関数
def update_position(x, v):
    new_x = [x[i] + v[i] for i in range(dimension)]
    return new_x


#粒子の速度の更新を行う関数
def update_velocity(x, v, p, g, w=1, ro_max=0.5,v_max=10):
    #パラメーターroはランダムに与える
    ro1 =random.uniform(0, ro_max)
    ro2 =random.uniform(0, ro_max)
    #粒子速度の更新を行う
    new_v = [int((w * v[i] + ro1 * (p[i] - x[i]) + ro2 * (g[i] - x[i])))  for i in range(dimension)]
    for i in range(dimension):
        if abs(new_v[i]) > v_max:
            new_v[i] = int(v_max * new_v[i] / abs(new_v[i]))
    return new_v

def main():
    w = 0.5
    w_best, w_worst = 1.25, 0.25
    x_min = [minimum for i in range(dimension)]
    x_max = [maximum for i in range(dimension)]

    # 粒子位置, 速度, パーソナルベスト, グローバルベストの初期化を行う
    ps = [[random.randint(x_min[j], x_max[j]) for j in range(dimension)] for i in range(N)]
    vs = [[0 for j in range(dimension)] for i in range(N)]

    personal_best_positions = list(ps)
    personal_best_scores = [criterion(p, x_min, x_max) for p in ps]
    best_particle = personal_best_scores.index(max(personal_best_scores))
    global_best_position = personal_best_positions[best_particle]

    for t in range(T):
        for n in range(N):
            x = ps[n]
            v = vs[n]
            p = personal_best_positions[n]

            if option >= 2:
                best_list = sorted(personal_best_positions)
                mu = bisect.bisect_left(best_list, p) + 1
                w = w_best - mu * (w_best - w_worst) / (N - 1)

            # 粒子の位置の更新を行う
            new_x = update_position(x, v)
            ps[n] = new_x

            # 粒子の速度の更新を行う
            new_v = update_velocity(new_x, v, p, global_best_position, w)
            vs[n] = new_v

            # 評価値を求め, パーソナルベストの更新を行う
            score = criterion(new_x, x_min, x_max)

            if max_or_min == 1:
                if score > personal_best_scores[n]:
                    personal_best_scores[n] = score
                    personal_best_positions[n] = new_x
            elif max_or_min == 0:
                if score < personal_best_scores[n]:
                    personal_best_scores[n] = score
                    personal_best_positions[n] = new_x

        # グローバルベストの更新を行う
        if max_or_min == 1:
            if filewrite >= 1: f.write(str(max(personal_best_scores)) + "\n")
            best_particle = personal_best_scores.index(max(personal_best_scores))
            global_best_position = personal_best_positions[best_particle]

        elif max_or_min == 0:
            if filewrite >= 1: f.write(str(min(personal_best_scores)) + "\n")
            best_particle = personal_best_scores.index(min(personal_best_scores))
            global_best_position = personal_best_positions[best_particle]


    # 最適解
    if max_or_min == 1:
        return max(personal_best_scores)
    elif max_or_min == 0:
        return min(personal_best_scores)


# --------------------------------------------------------------

n = int(input())
ga, sa, ba = [int(i) for i in input().split()]
gb, sb, bb = [int(i) for i in input().split()]
maximum = n
minimum = 0

if max_or_min == 1:
    best = -float('inf')
    for i in range(iter):
        if filewrite >= 2:
            option = i
        if filewrite >= 1:
            with open('result_' + str(option) + '.txt', 'w') as f:
                best = max(best, main())
        else:
            best = max(best, main())
elif max_or_min == 0:
    best = float('inf')
    for i in range(iter):
        if filewrite >= 2:
            option = i
        if not filewrite >= 1:
            with open('result_' + str(option) + '.txt', 'w') as f:
                best = min(best, main())
        else:
            best = min(best, main())

#print(best)

n = -best
maximum = n
minimum = 0
ga, gb = gb, ga
sa, sb = sb, sa
ba, bb = bb, ba

if max_or_min == 1:
    best = -float("inf")
    for i in range(iter):
        if filewrite >= 2: option = i
        if filewrite >= 1:
            with open('result_' + str(option) + ".txt", 'w') as f:
                best = max(best, main())
        else:
            best = max(best, main())

elif max_or_min == 0:
    best = float("inf")
    for i in range(iter):
        if filewrite >= 2: option = i
        if filewrite >= 1:
            with open('result_' + str(option) + ".txt", 'w') as f:
                best = min(best, main())
        else:
            best = min(best, main())

print(best)