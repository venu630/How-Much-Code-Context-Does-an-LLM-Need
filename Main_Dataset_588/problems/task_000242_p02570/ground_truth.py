    if(gc!=1):print("not coprime")
    else:
        lp=SieveOfEratosthenes(k)
        for i in l:
            for j in lp:
                if(i%j==0):
                    if(d[j]==1):
                        f1=1
                        break
                    d[j]=1
            if(f1):break
        if(f1):
            print("setwise coprime")
        else:
            print("pairwise coprime")
