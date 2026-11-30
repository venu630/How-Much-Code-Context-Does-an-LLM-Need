# ... 




 
    def set_on_number(self, on_number):

    # ... 

inp = input()
st = inp.split()
[MASK]

 
lamp_sorted_list = sorted(lamp_dictionary.keys())  # つながっているスイッチの少ない順
lamps_list = []  # 小さい順に並べたlampのりすと
for connected_number in lamp_sorted_list:
    lamps = lamp_dictionary[connected_number]
    for lamp in lamps:
        lamps_list.append(lamp)
# スウイッチを決定していく

switch_list = [0 for _ in range(n+1)]  # 0:not decided 1:on 2:off


 
def decide_switch(i):

    # 可能な数を返す
    if i == len(lamps_list):
        return 1
    lamp = lamps_list[i]
    able_decide_switches = []

    # ... 

                for inde, num in enumerate(chang):
                    switch_list[able_decide_switches[inde]] = 0
        return total_able_change_count

# ... 