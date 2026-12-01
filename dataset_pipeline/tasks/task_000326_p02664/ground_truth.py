                if(i==0 and s[i]=="?"):
                    if(i+1<len(s) and s[i+1]=="D"):
                        s[i]="P"
                    else:
                        s[i]="D"
                elif(i==len(s)-1 and s[i]=="?"):
                    if(i-1>=0 and s[i-1]=="D"):
                        s[i]="D"
                    else:
                        s[i]="P"
