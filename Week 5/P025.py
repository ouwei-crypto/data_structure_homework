# -*- coding: utf-8 -*-
num_str = input()
total = 0
for digit in num_str:
    total += int(digit) ** 2
print(total)