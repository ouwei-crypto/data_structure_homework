# -*- coding: utf-8 -*-
num = int(input())
half_num = num // 2
half_str = str(half_num)
trans_table = str.maketrans('0123456789', 'abcdefghij')
result_str = half_str.translate(trans_table)
print(f"{half_num} {result_str}")