if give_sample_input is not None:
      
    def input():
        return sample_input_list.pop(0)
        
from collections import deque


def convert_ACGT_to_int(acgt_str):
          
        for char in acgt_str:
              
            [MASK]
        
        return result


def binary_search(increasing_list, elem):
      
        
    
    while index_max - index_min >= 2:
              
        if increasing_list[index_middle] == elem:
            return (True, index_middle + 1)
        elif increasing_list[index_middle] > elem:
              
        else:
              
            
    if index_max >= index_min:
        if increasing_list[index_max] == elem:
            return (True, index_max + 1)
        elif increasing_list[index_min] == elem:
            return (True, index_min + 1)
        elif increasing_list[index_max] < elem:
            return (False, index_max + 1)
        elif increasing_list[index_min] > elem:
            return (False, index_min)
        elif increasing_list[index_min] < increasing_list[index_max]:
            return (False, index_max)
        elif increasing_list[index_min] == increasing_list[index_max]:
              
            if elem < val:
                return (False, index_min)
            else:
                return (False, index_max + 1)
        else:
            assert False
                
                
    
    if index_max < index_min:
        return (False, None)


class Dict (object):
    
    def __init__(self):
          
        pass
        
    def insert(self, item):
           
        if index is None:
            self.data.append(item)
        else:
            self.data.insert(index, item)
    
    def find(self, item):
        return binary_search(list(self.data), item)[0]


  input()
for n in range(num_of_commands):
      input()
        
    if command == 'insert':
        dict.insert(convert_ACGT_to_int(data))
    else:
        if dict.find(convert_ACGT_to_int(data)):
            print('yes')
        else:
            print('no')