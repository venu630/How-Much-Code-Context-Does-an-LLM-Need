        while len(datas) != count:
            lines = getLines(count-1,line_max,i+1)
            if len(lines) > 0:
                for line in lines:
                    tmp = datas[:]
                    tmp.extend(line)
                    if(len(tmp) == count):
                        ret.append(tmp)
                break
            else:
                #
                break
