                if manm[i] > dpp[i]+1 and manm[i] > dpip+1:
                    dpq[i] = manm[i]
                    if manm[q] < manm[i]:
                        do.append((q,manm[i]))
                else:
                    if dpp[i]+1 > dpip+1:
                        dpq[i] = dpq[i]+1
                    else:
                        dpq[i] = dpip+1
                    if manm[q] < dpq[i]:
                        do.append((q,dpq[i]))
                    do.append((i,dpq[i]))
