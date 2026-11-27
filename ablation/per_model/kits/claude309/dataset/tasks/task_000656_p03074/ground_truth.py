        if s == "0" and in_one_seq:
            arc.append(one_count)
            one_count = 0
            zero_count += 1
            in_one_seq = False

        elif s == "0" and not in_one_seq:
            zero_count += 1


        elif s == "1" and in_one_seq:
            one_count += 1
        
        else:
            arc.append(zero_count)
            zero_count = 0
            one_count += 1
            in_one_seq = True
