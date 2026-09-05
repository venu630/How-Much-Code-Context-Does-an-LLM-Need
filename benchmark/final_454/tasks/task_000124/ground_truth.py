            if len(s)<=len(S):
                check=all(S[j]==s[-j-1] for j in range(len(s)))
                if check:
                    if len(s)==len(S):
                        next_node=(0,"")
                    else:
                        next_node=(0,S[len(s):])
                    next_id=iddata[next_node]
                    edge[i].append((next_id,c))
            else:
                check=all(S[j]==s[-j-1] for j in range(len(S)))
                if check:
                    if len(s)==len(S):
                        next_node=(1,"")
                    else:
                        next_node=(1,s[:len(s)-len(S)])
                    next_id=iddata[next_node]
                    edge[i].append((next_id,c))
