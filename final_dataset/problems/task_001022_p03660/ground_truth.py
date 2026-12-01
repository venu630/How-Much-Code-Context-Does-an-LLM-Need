if len(pre)%2:
    try:
        l.remove((pre[len(pre)//2],pre[len(pre)//2+1]))
    except:
        l.remove((pre[len(pre)//2+1],pre[len(pre)//2]))
else:
    try:
        l.remove((pre[len(pre)//2-1],pre[len(pre)//2]))
    except:
        l.remove((pre[len(pre)//2],pre[len(pre)//2-1]))
