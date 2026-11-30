# ... 




 
    def set_on_number(self, on_number):

    # ... 

lamp_list = []
for i in range(m):
    inp = input()
    st = inp.split()
    k = int(st[0])
    connected_switches = []
    for j in range(k):
        s = int(st[j+1])
        connected_switches.append(s)
    lamp_list.append(Lamp(i+1, connected_switches))
# input p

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