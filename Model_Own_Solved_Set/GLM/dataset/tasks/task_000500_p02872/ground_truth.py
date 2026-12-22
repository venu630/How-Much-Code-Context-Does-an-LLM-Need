        if state==0:
            r=len(g[cur])
            dest,dist=g[cur][random.randint(0,r-1)]
            state=1
            move.append(dest)
            dist-=1
            if dist==0:
                state=0
                cur=dest
        else:
            move.append(dest)
            dist-=1
            if dist==0:
                state=0
                cur=dest
