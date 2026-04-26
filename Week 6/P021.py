# -*- coding: utf-8 -*-
n, m = map(int, input().split())
if n > m:
    n, m = m, n
results = []
for i in range(n, m + 1):
    sum_of_cubes = sum(int(digit) ** 3 for digit in str(i))
    if sum_of_cubes == i:
        results.append(str(i))
if results:
    print(" ".join(results))
else:
    print("-1")