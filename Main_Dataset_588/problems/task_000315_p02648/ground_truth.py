            elif sum_weight == self.max_weight: #max_weightに達しているので他のxは0
                evaluate_list.append(0)
                continue
            else:
                if sum_weight + self.target_array[self.index_list[index],1] < self.max_weight: # x=1にしてもmax_weightに到達しないとき
                    sum_weight += self.target_array[self.index_list[index],1]
                    evaluate_list.append(1)
                else: # 0 < x <= 1 となるとき
                    evaluate_list.append((self.max_weight - sum_weight)/self.target_array[self.index_list[index],1])
                    sum_weight = self.max_weight
                    if (self.max_weight - sum_weight) == self.target_array[self.index_list[index],1]: # x=1のとき、暫定解を入れ替える
                        evaluate_list_count = len(evaluate_list)
                        for i in range(evaluate_list_count, len(self.index_list)): # 決まっていないxは全部0を入れる
                            evaluate_list.append(0)
                        self.target_ans = np.dot(np.array(evaluate_list), self.target_array[:,2]) # 暫定解 target_ansの入れ替え　
                        self.answer_val = evaluate_list # 暫定解 answer_valの入れ替え
                        return False # 分岐終了
