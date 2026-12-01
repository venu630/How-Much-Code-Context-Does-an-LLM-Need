for i in range(1,N+1):

    #print (tree,lazy)

    #i <= x では1を選ばなくてはいけない　bが1の時0 bが0の時1
    #i > x では0を選ばなくてはいけない   bが0の時0 1の時1

    for r in rlis[i]:
        newnum = rmq_LST(0,r,tree,lazy)

        oldnum = getfrom_index_LST(r,tree,lazy)
        if newnum < oldnum:
            upd_point_LST(r,newnum,tree,lazy)
    
    if b[i-1] == 0:
        add_LST(i,N+1,1,tree,lazy)
    else:
        add_LST(0,i,1,tree,lazy)
