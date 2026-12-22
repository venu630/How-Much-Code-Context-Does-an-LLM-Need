    for i in range(time10+1):
        yex=y-10000*i#これで10000円の部分を考えている
        time5=yex//5000
        for j in range(time5+1):
            yey=yex-5000*j
            time1=yey/1000
            #print(i,j,int(time1))
            if (i+j+time1)==n:
                print(str(i)+" "+str(j)+" "+str(int(time1)))
                sys.exit()
