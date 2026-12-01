        for x1,y1,x2,y2,h in a:
            ps = [(x1,y1), (x1,y2), (x2,y1), (x2,y2)]
            for p1,p2 in itertools.combinations(ps, 2):
                if kosa(sp,ep,p1,p2):
                    return 0
                for p in [sp,ep]:
                    dc = distance3(p1,p2,p)
                    if td[h] > dc:
                        td[h] = dc

            for p in ps:
                dc = distance3(sp,ep,p)
                if td[h] > dc:
                    td[h] = dc
