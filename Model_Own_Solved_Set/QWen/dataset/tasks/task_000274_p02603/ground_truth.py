        elif bos[i]==0:
            urukabu=0
            kaukabu=0
            for j in range(kabu+1):
                kaukabu=(a[i]*j+now)//a[i]
                temp=j*a[i]+now-((a[i]*j+now)//a[i])*a[i]
                if now>=temp:
                    now=temp
                    urukabu=j
            kabu=kabu+kaukabu-urukabu
