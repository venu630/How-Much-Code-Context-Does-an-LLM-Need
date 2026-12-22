    for mov in range(4):
        # 計算量の削減!!!!!
        if mov == l_mov or (mov_flag and mov == ll_mov):
            continue

        # パズルを動かす
        n_status = status.move(mov)

        # 揃ったか?
        if num + 1 == depth:
            if n_status.Cp == solved.Cp and n_status.Eo == solved.Eo:
                flag = True
                break
        else:
            flag = flag or dfs(n_status, depth, num + 1, mov, l_mov)
