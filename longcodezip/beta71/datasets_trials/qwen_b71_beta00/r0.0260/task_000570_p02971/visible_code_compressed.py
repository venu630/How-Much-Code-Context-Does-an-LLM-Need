"""長さNの整数A1,A2,...,ANが与えられる。1以上N以下の各整数iに対し、数列中のAiを除くN-1個の要素のうち、最大の値を求める

    N (int): 数列の個数
        Nは整数
        2≦N≦200000
    Ai...N list(int): 数列中の各整数
        整数
        1≦Ai≦200000

考え方として、最大の数値のインデックスが指定された場合は2番目に大きな値を、
それ以外は最大の数値を出力するようにすることで、数列全体を調査するコストを最小に減らすことができる。

Raises:
    ValueError: 数列の個数に制約外の値が指定された場合
"""

from typing import List, Any, Iterable


SEQUENCE_LEN_MIN = 2
SEQUENCE_LEN_MAX = 200000
NUMERIC_MIN = 1
NUMERIC_MAX = 200000

# ... 















def get_sequence_from_stdin(length: int) -> List[int]:
    """標準入力から数列を作成する

    Args:
        length (int): 作成する数列の個数

    Returns:
        List[int]: 数列
   """
    result = []
    [MASK]
    return result

# ... 