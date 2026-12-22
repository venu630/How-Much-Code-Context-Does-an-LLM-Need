        for k in range(30, -1, -1):
            # x + 2^k <= A[i] ならば、pos + k に 1 を入れる
            ADD(x_pos, POW + k, y_pos)
            LT(y_pos, a_plus_one, pos + k)
            # x の値を更新する。
            # 2^k or 0 を z につくったあと、x に加算
            z_pos = TMP + 3
            ADD(pos + k, 2, z_pos)  # 1 or 0
            for i in range(k):
                ADD(z_pos, z_pos, z_pos)
            ADD(x_pos, z_pos, x_pos)
