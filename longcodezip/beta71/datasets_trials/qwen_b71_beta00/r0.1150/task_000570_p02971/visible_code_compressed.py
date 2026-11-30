    ValueError: 数列の個数に制約外の値が指定された場合
"""
 

    # ... 










    def _max_value(self, idx: int) -> int:
        """指定されたインデックスの値を除く、数列中の最大値を求める

        Args:
            idx (int): 指定されたインデックス
        """
        if idx == self.first_largest_num_info.index:
            return self.second_largest_num_info.value
        else:
            return self.first_largest_num_info.value

# ... 





 

def get_sequence_from_stdin(length: int) -> List[int]:
    """標準入力から数列を作成する
 

    # ... 

    result = []
    [MASK]

    return result

# ... 