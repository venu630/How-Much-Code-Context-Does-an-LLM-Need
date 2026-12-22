        if first_counter >= second_total_count:
            if len(second_items) == 0:
                print(first_total_count - first_counter + second_total_count)
            else:
                second_counter, second_value = second_items.pop(0)
                print(first_total_count - first_counter + second_total_count - second_counter)
        else:
            if len(first_items) == 0:
                print(first_total_count + second_total_count - second_counter)
            else:
                first_counter, first_value = first_items.pop(0)
                print(first_total_count - first_counter + second_total_count - second_counter)
