# -*- coding: utf-8 -*-
a, n = map(int, input().split())
terms = [str(a) * i for i in range(1, n + 1)]
equation = "+".join(terms)
total_sum = sum(int(x) for x in terms)
print(f"{equation}={total_sum}")