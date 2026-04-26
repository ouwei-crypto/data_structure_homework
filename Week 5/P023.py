# -*- coding: utf-8 -*-
a, b = map(int, input().split())
sum_of_squares = a * a + b * b
if sum_of_squares >= 100:
    print(sum_of_squares // 100)
else:
    print(sum_of_squares)