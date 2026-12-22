for i in range(0,q):
    s= [int(x) for x in input().split()]
    p0=Point(s[0],s[1])
    p1=Point(s[2],s[3])
    p2=Point(s[4],s[5])
    p3=Point(s[6],s[7])
    s1=Segment(p0,p1)
    s2=Segment(p2,p3)
    rt=getCrossPoint(s1,s2)
    print("{:.12f},{:.12f}".format(rt.x,rt.y))
