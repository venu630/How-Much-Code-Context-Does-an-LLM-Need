    if (X+Y)%3==0:
        n=(X+Y)//3
        X-=n
        Y-=n
        facs=facs(10**6+1,mod)
        if X<0 or Y<0:
            print(0)
            return
        ans=(facs[X+Y])*pow(facs[X]*facs[Y],mod-2,mod)
    else:
        print(0)
