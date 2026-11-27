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

    on_count = 0
    for switch in lamp.connected_switches:
        if switch_list[switch] == 0:
            able_decide_switches.append(switch)
        elif switch_list[switch] == 1:
            on_count += 1
    # 少なくとも可能なスイッチのパターが一つあれば次のランプを調べる
    p = lamp.on_number

    # ... 

                for inde, num in enumerate(chang):
                    switch_list[able_decide_switches[inde]] = 0
        return total_able_change_count




def make_list(l, i, max_n):
    ol = copy.deepcopy(l)
    il = copy.deepcopy(l)
    ol.append(0)
    il.append(1)
    if i == max_n:
        return [ol, il]
    ooo = make_list(ol, i+1, max_n)
    iii = make_list(il, i+1, max_n)
    for ii in iii:
        ooo.append(ii)
    return ooo
    # return make_list(ol, i+1, max_n).extend(make_list(il, i+1, max_n))

ans = decide_switch(0)
print(int(ans/2))