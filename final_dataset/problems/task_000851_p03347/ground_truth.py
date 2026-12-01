    if num <= ind:
        if pre-1 != num:
            ans+=num
            pre = num
        else:
            # nice
            pre = num
    else:
        print(-1)
        sys.exit()
