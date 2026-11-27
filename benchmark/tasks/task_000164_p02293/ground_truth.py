for _ in range(N):
    x0,y0,x1,y1,x2,y2,x3,y3 = inpl()
    p0 = Point(x0,y0)
    p1 = Point(x1,y1)
    p2 = Point(x2,y2)
    p3 = Point(x3,y3)
    if isToleranceLine(p0,p1,p2,p3) <= 0:
        print(2)
    else:
        p3 = p2 + Point((p3-p2).y,-(p3-p2).x)
        if isToleranceLine(p0,p1,p2,p3) <= 0:
            print(1)
        else:
            print(0)
