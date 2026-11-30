h,w,k=map(int,input().split())
sn = [[-1 for i in range(h)] for i in range(w)]
    tmp=input()
        sn[x][y]=int(tmp[x:x+1])
        sum_white=sn[x][y]
    global w,h,k,sn_count
    x_to=0
    y_to=0
        x_from=x_to
            x_to=linew[areaw]-1
            x_to=w
            y_from=y_to
                y_to=lineh[areah]-1
                y_to=h
            count=0
                    count+=sn[x][y]
                         
        y_to=0
     
    ret= []
         
        datas= []
        datas.append(i)
        [MASK]
            ret.append(datas)
     
    print(0)
    exit()
area_count_min = math.ceil(sum_white / k)
    global linew_count,lineh_count,line_count,area_count_min
    area_count=0
        linew_count+=1
        lineh_count-=1
            line_count+=1
                lineh_count=9
                linew_count=line_count-lineh_count
                lineh_count=line_count
                linew_count=0
        area_count= (lineh_count+1)* (linew_count+1)
not_find_flg = True
line_count = lineh_count = linew_count =0
setNextLineCount()
    linehs=getLines(lineh_count,h-1)
    linews=getLines(linew_count,w-1)
        break2_flg=False
                not_find_flg=False
                break2_flg=True
                
            
        setNextLineCount()
print(line_count)