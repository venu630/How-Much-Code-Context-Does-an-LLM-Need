    for i in range(x, k+1):
        # choose min Sushi not reducing the x
        sz_before = len(Sa)
        Sa = pick_harmless(Sa)
        if len(Sa) == sz_before: continue
        # choose max Sushi adding x+1
        Sa = add_more_kind(Sa, S)
        # update maxi
        tmp = sati(Sa)
        logging.debug("tmp:%s, current maxi:%s" % (tmp, maxi))
        maxi = max(maxi, tmp)
