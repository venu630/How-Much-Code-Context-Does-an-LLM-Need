    S=inp()
    T=inp()
    print(solve(S, T))
    sn=len(S)
    tn=len(T)
    sd= [[sn+1]* (sn+1), [sn+1]* (sn+1)]
        idx=ord(S[i])-ord('0')
            if sd[idx][j] != sn + 1:
                
            sd[idx][j]=i+1
    td= [[tn+1]* (tn+1), [tn+1]* (tn+1)]
        idx=ord(T[i])-ord('0')
            if td[idx][j] != tn + 1:
                
            td[idx][j]=i+1
    sb= [[[]for _ in range(sn+2)]for _ in range(2)]
            sb[b][sd[b][i]].append(i)
        sb[b][sn+1].append(sn+1)
    tb= [[[]for _ in range(tn+2)]for _ in range(2)]
            tb[b][td[b][i]].append(i)
        tb[b][tn+1].append(tn+1)
    INF=max(sn,tn)+2
    arr_temp= [INF]* (tn+2)
    dists= [array.array('i',arr_temp)for _ in range(sn+2)]
    q=set()
    q.add((sn+1,tn+1))
    d=0
    [MASK]
    ans= []
    i,j=0,0
    d=dists[0][0]
        ni=sd[0][i]if i<sn+1else sn+1
        nj=td[0][j]if j<tn+1else tn+1
        if dists[ni][nj] == d - 1:
            ans.append('0')
        else:
            ans.append('1')
            ni=sd[1][i]if i<sn+1else sn+1
            nj=td[1][j]if j<tn+1else tn+1
        i=ni
        j=nj
        d-=1
    
     sys.stdin.readline()
     
        
    if DEBUG:
        print(*value, sep=sep, end=end)
if __name__ == '__main__':
    main()