    for s in S:
        flag = True
        for ng in NG:
            if not flag:
                break
            if len(s)!=len(ng):
                continue
            f = True
            for i,t in enumerate(ng):
                if s[i]!=t and t!="*":
                    f = False
                    break
            if f:
                flag = False
                break
        if not flag:
            ans.append("*"*len(s))
        else:
            ans.append(s)
