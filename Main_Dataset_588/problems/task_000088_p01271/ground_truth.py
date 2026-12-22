        for i in range(1,h+2):
            for j in range(1,w+2):
                if la[i][j] == 'L':
                    ls = (i,j)
                elif la[i][j] == '%':
                    lp = (i,j)
                if ra[i][j] == 'R':
                    rs = (i,j)
                elif ra[i][j] == '%':
                    rp = (i,j)
