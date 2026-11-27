        if sortedlst.count(0) != 0:
            ans.append(sortedlst.index(0))
            if sortedlst[-1] != 0:
                c = ans[0]         
                while sortedlst[c] <= 0:
                    c += 1
                ans.append(c)
            else:
                ans.append(-2)
        #0が存在しないケースは、最初のインデックスを-1にする
        else:
            ans.append(-1)
            c = 0
            if sortedlst[-1] != 0:
                while sortedlst[c] <= 0:
                    c += 1
                ans.append(c)
            else:
                ans.append(-2)
