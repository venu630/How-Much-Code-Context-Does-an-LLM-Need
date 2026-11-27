if give_sample_input is not None:
    sample_input_list=sample_input[give_sample_input].split('\n')
    def input():
         
def convert_ACGT_to_int(acgt_str):
        result=0
        for char in acgt_str:
            result*=5
            [MASK]
         
def binary_search(increasing_list, elem):
    index_min=0
    index_max=len(increasing_list)-1
    while index_max - index_min >= 2:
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
         
class Dict (object):
    def __init__(self):
        self.data=deque()
        pass
    def insert(self, item):
        index=binary_search(list(self.data),item)[1]
        if index is None:
            self.data.append(item)
        else:
            self.data.insert(index,item)
    def find(self, item):
         
input()
for n in range(num_of_commands):
    input_str=input()
    command,data=input_str.split(' ')
    if command == 'insert':
        dict.insert(convert_ACGT_to_int(data))
    else:
        if dict.find(convert_ACGT_to_int(data)):
            print('yes')
        else:
            print('no')