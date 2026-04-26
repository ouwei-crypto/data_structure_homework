# -*- coding: utf-8 -*-
money, years, rate = map(float, input().split(','))
total_sum = money * ((1 + rate) ** years)
print(round(total_sum, 2))