while True:
    n = int(input())
    if n == 0:
        break
    x_y_z_r_num = [list(map(float, input().split())) + [i] for i in range(n)]
    info = []
    for i in itertools.combinations(x_y_z_r_num, 2):
        dis = math.sqrt(sum((px - qx) ** 2.0 for px, qx in zip(i[0][:3], i[1][:3])))
        if i[0][3] + i[1][3] >= dis:
            info.append([i[0][4], i[1][4], 0.00])
        else:
            info.append([i[0][4], i[1][4], dis - i[0][3] - i[1][3]])
    print(digit_print(round(sum(i[2] for i in minimum_spanning_tree(n, info)), 3), 3))
