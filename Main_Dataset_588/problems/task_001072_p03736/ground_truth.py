    for i in range(2,Q+1):
        testx1=rmqx.query(0,x[i-1])[0]+x[i-1]+Sy[i-2]
        testx2=rmqx.query(x[i-1],N+1)[1]-x[i-1]+Sy[i-2]
        dpx=min(testx2,testx1)

        testy1=rmqy.query(0,x[i-1])[0]+x[i-1]+Sx[i-2]
        testy2=rmqy.query(x[i-1],N+1)[1]-x[i-1]+Sx[i-2]
        dpy=min(testy2,testy1)

        rmqx.update(x[i-2],(dpy-Sy[i-1]-x[i-2],dpy-Sy[i-1]+x[i-2]))
        rmqy.update(x[i-2],(dpx-Sx[i-1]-x[i-2],dpx-Sx[i-1]+x[i-2]))
        test1=min(test1,dpx+Sx[Q-1]-Sx[i-1])
        test2=min(test2,dpy+Sy[Q-1]-Sy[i-1])
