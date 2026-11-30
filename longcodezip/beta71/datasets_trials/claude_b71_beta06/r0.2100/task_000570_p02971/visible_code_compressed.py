考え方として、最大の数値のインデックスが指定された場合は2番目に大きな値を、
それ以外は最大の数値を出力するようにすることで、数列全体を調査するコストを最小に減らすことができる。
 
Raises:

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



    def all_max_value(self) -> Iterable[int]:
        """数列全てのインデックスに対して、インデックスの値を除く、数列中の最大値を求める
        """
        for i in range(self.sequence_length):
            yield self._max_value(i)

# ... 




 

def get_sequence_from_stdin(length: int) -> List[int]:
    """標準入力から数列を作成する
 

    # ... 

    result = []
    [MASK]

    return result

# ... 