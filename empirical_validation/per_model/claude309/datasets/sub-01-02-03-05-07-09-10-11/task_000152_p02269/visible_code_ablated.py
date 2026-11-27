if give_sample_input is not None:
    sample_input_list=sample_input[give_sample_input].split('\n')
         
        result=0
            result*=5
            [MASK]
         
    index_min=0
    index_max=len(increasing_list)-1
        index_middle=int((index_min+index_max)/2)
        if increasing_list[index_middle] == elem:
             
        elif increasing_list[index_middle] > elem:
            index_max=index_middle
        else:
            index_min=index_middle
    if index_max >= index_min:
        if increasing_list[index_max] == elem:
             
        elif increasing_list[index_min] == elem:
             
        elif increasing_list[index_max] < elem:
             
        elif increasing_list[index_min] > elem:
             
        elif increasing_list[index_min] < increasing_list[index_max]:
             
        elif increasing_list[index_min] == increasing_list[index_max]:
            val=increasing_list[index_min]
            if elem < val:
                 
            else:
                 
        else:
            assert False
    if index_max < index_min:
         
        self.data=deque()
        pass
        index=binary_search(list(self.data),item)[1]
        if index is None:
            self.data.append(item)
        else:
            self.data.insert(index,item)
         
input()
    input_str=input()
    command,data=input_str.split(' ')
    if command == 'insert':
        dict.insert(convert_ACGT_to_int(data))
    else:
        if dict.find(convert_ACGT_to_int(data)):
            print('yes')
        else:
            print('no')