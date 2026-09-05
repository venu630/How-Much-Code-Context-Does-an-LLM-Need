    if w_list[i] + find_min(hpq[i]) == c:
        _, hpq[i] = pop(hpq[i])
        ml = True
    elif w_list[i] + w_list[rig[i]] == c:
        ml = mr = True
    elif find_min(hpq[i]) + find_second_min(hpq[i]) == c:
        _, hpq[i] = pop(pop(hpq[i])[1])
    else:
        _, hpq[i] = pop(hpq[i])
        mr = True
