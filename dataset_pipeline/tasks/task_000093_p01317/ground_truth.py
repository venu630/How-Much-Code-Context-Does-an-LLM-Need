        for j in range(n):
            # 陸路のみ
            # 船の位置は変わらず
            dp2[j] = dp1[j] + dplb[c]

            dpljc = dpl[j][c]
            dpsj = dps[j]
            tmp = dp2[j]

            for k in range(n):
                # 海路あり
                # kに船があるとき
                # v[i-1]→(陸路)→k→(海路)→j→(陸路)→v[i]
                # この時船はjに保管される
                tmp1 = dpk[k] + dpsj[k] + dpljc
                if tmp > tmp1:
                    tmp = tmp1

            dp2[j] = tmp
