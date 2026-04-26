# -*- coding: utf-8 -*-
n = int(input())
total_sum = 0
for i in range(1, n + 1):
    sign = (-1) ** (i - 1)
    denominator = 2 * i - 1
    total_sum += sign * (1 / denominator)
print(round(total_sum, 4))