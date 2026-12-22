for i in range(m):
    p = int(st[i])
    lamp_c = lamp_list[i]
    lamp_c.set_on_number(p)
    k = lamp_c.connected_number
    if k in lamp_dictionary:
        lamps = lamp_dictionary[k]
        lamps.append(lamp_c)
    else:
        lamp_dictionary[k] = [lamp_c]
