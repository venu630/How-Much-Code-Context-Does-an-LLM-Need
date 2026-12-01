        elif s_list[i] != "b" and s_list[i+1] != "b" and Num_B != 0:
            s_list[i+2] = "b"
            Num_B -=1
            i +=1    
         
        elif s_list[i] != "c" and s_list[i+1] != "c" and Num_C != 0:
            s_list[i+2] = "c"
            Num_C -=1
            i +=1
        else:
            return 1
            break
