                while len(q) > qt:
                    qi,qj = q[qt]
                    qt += 1
                    for di,dj in dd:
                        ni = qi + di
                        nj = qj + dj
                        if sf[ni][nj] or a[ni][nj] != c:
                            continue
                        sf[ni][nj] = bi
                        q.append((ni,nj))
