import sys

input=sys.stdin.readline

def check_intersection(ax, ay, bx, by, cx, cy, dx, dy):
    dax, day = ax - bx, ay - by
    dcx, dcy = cx - dx, cy - dy
    ta = dcx * (ay - cy) + dcy * (cx - ax)
    tb = dcx * (by - cy) + dcy * (cx - bx)
    tc = dax * (cy - ay) + day * (ax - cx)
    td = dax * (dy - ay) + day * (ax - dx)
    return tc * td < 0 and ta * tb < 0

R,C,N=map(int,input().split())

def is_on_edge(x,y):
    return x==0 or x==R or y==0 or y==C

line=[]
for i in range(0,N):
    x1,y1,x2,y2=map(int,input().split())
    if is_on_edge(x1,y1) and is_on_edge(x2,y2):
        line.append([x1,y1,x2,y2])

def condition():
    global R,C,line
    n=len(line)
    def is_on_xaxis(x,y):
        return y==0 or y==C

    def is_on_yaxis(x,y):
        return x==0 or x==R

    xaxis=True
    for i in range(0,n):
        x1,y1,x2,y2=line[i]
        if (not is_on_xaxis(x1,y1) ) and (not is_on_xaxis(x2,y2)):
            xaxis=False
            break

    yaxis=True
    for i in range(0,n):
        x1,y1,x2,y2=line[i]
        if (not is_on_yaxis(x1,y1) ) and (not is_on_yaxis(x2,y2)):
            yaxis=False
            break

    if xaxis:
        X={0:[],C:[]}
        for i in range(0,n):
            x1,y1,x2,y2=line[i]
            if y1 == y2:
                            X[y1].append([x1, y1, x2, y2])
                        else:
                            if x1 == x2:
                                if y1 > y2:
                                    y1, y2 = y2, y1
                                X[0].append([x1, y1, x2, y2])
                            else:
                                if y1 > y2:
                                    x1, y1, x2, y2 = x2, y2, x1, y1
                                X[C].append([x1, y1, x2, y2])

        m=len(X[0])
        k=len(X[C])
        X[0].sort()
        X[C].sort()
        for i in range(0,m-1):
            x1,y1,x2,y2=X[0][i]
            x3,y3,x4,y4=X[0][i+1]
            if check_intersection(x1,y1,x2,y2,x3,y3,x4,y4):
                print("NO")
                exit()
            else:
                if y1==y2:
                    if x2>=x3>=x1:
                        print("NO")
                        exit()

        for i in range(0,k-1):
            x1,y1,x2,y2=X[C][i]
            x3,y3,x4,y4=X[C][i+1]
            if check_intersection(x1,y1,x2,y2,x3,y3,x4,y4):
                print("NO")
                exit()
            else:
                if y1==y2:
                    if x2>=x3>=x1:
                        print("NO")
                        exit()
        if X[C]:
            for i in range(0,m):
                x1,y1,x2,y2=X[0][i]
                if y2==C:
                    start=0
                    end=k-1
                    while end-start>1:
                        test=(end+start)//2
                        if X[C][test][0]>=x2:
                            end=test
                        else:
                            start=test

                    if X[C][start][0]>=x2:
                        index=start
                    else:
                        if X[C][end][0]>=x2:
                            index=end
                        else:
                            index=k
                    #index-1,indexのやつと交差判定
                    if index!=0:
                        x3,y3,x4,y4=X[C][index-1]
                        if check_intersection(x1,y1,x2,y2,x3,y3,x4,y4):
                            print("NO")
                            exit()
                        else:
                            if y3==y4:
                                if x4>=x2>=x3:
                                    print("NO")
                                    exit()
                    if index!=k:
                        x3,y3,x4,y4=X[C][index]
                        if check_intersection(x1,y1,x2,y2,x3,y3,x4,y4):
                            print("NO")
                            exit()
                        else:
                            if y3==y4:
                                if x4>=x2>=x3:
                                    print("NO")
                                    exit()

        if X[0]:
            for i in range(0,k):
                x1,y1,x2,y2=X[C][i]
                if y2==0:
                    start=0
                    end=m-1
                    while end-start>1:
                        test=(end+start)//2
                        if X[0][test][0]>=x2:
                            end=test
                        else:
                            start=test

                    if X[0][start][0]>=x2:
                        index=start
                    else:
                        if X[0][end][0]>=x2:
                            index=end
                        else:
                            index=m
                    #index-1,indexのやつと交差判定
                    if index!=0:
                        x3,y3,x4,y4=X[0][index-1]
                        if y3==y4:
                            if x4>=x2>=x3:
                                print("NO")
                                exit()

                    if index!=m:
                        x3,y3,x4,y4=X[0][index]
                        if y3==y4:
                            if x4>=x2>=x3:
                                print("NO")
                                exit()
        print("YES")

    elif yaxis:
        r=R
        c=C
        C=r
        R=c
        for i in range(0,n):
            x1,y1,x2,y2=line[i]
            line[i]=[y1,x1,y2,x2]
        condition()
    else:
        print("NO")
        exit()

condition()
