        if lstable[t] < 0:
            lmssubord[cnt] = t
            cntlen = lmssublen[lstable[t]]
            if cntlen == lmssublen[lstable[lmssubord[cnt-1]]] and S[t:t+cntlen] == S[lmssubord[cnt-1]:lmssubord[cnt-1]+cntlen]:
                repet = True
                lstable[t] = lstable[lmssubord[cnt-1]]
                #ここでlstableはLMSsubstringについて同じものをまとめたものを格納するようになっている
                cnt += 1
                continue
            cnt += 1
