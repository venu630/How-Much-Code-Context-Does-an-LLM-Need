    sample_input_list=sample_input[give_sample_input].split('\n')
    def input():
        return sample_input_list.pop(0)
        


def convert_ACGT_to_int(acgt_str):
        result=0
        for char in acgt_str:
            result*=5
            [MASK]
        
        return result


def binary_search(increasing_list, elem):
    index_min=0
    index_max=len(increasing_list)-1
    
    while index_max - index_min >= 2:
        index_middle=int((index_min+index_max)/2)
            return (True,index_middle+1)
            index_max=index_middle
            index_min=index_middle
            
            return (True,index_max+1)
            return (True,index_min+1)
            return (False,index_max+1)
            return (False,index_min)
            return (False,index_max)
            val=increasing_list[index_min]
                return (False,index_min)
                return (False,index_max+1)
            assert False
                
                
    
        return (False,None)


class Dict (object):
    
    def __init__(self):
        self.data=deque()
        pass
        
    def insert(self, item):
        index=binary_search(list(self.data),item)[1]
            self.data.append(item)
            self.data.insert(index,item)
    
    def find(self, item):
        return binary_search(list(self.data),item)[0]


input()
for n in range(num_of_commands):
    input_str=input()
    command,data=input_str.split(' ')
        dict.insert(convert_ACGT_to_int(data))
            print('yes')
            print('no')