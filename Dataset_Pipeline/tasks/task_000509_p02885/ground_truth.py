            for root in edge[cn]:
                nd = root // 1000
                nn = root % 1000

                d_old = dis[nn]
                if nd > nokori_nenryou:
                    c_new = (cd // L + 1) * L + nd
                else:
                    c_new = cd + nd

                if c_new < d_old:
                    dis[nn] = c_new
                    q.append(nn + c_new*1000)
