            for y in range(y1+1,y2):
                r1 = _f(x1,y,x2,y2)
                if r1[0] < 0:
                    continue
                r2 = _f(x1,y1,x2,y)
                if r2[0] < 0:
                    continue
                tr = (r1[0]+r2[0], min(r1[1], r2[1]))
                if r < tr:
                    r = tr
