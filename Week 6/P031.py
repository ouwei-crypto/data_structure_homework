# -*- coding: utf-8 -*-
s = input()
result = []
for i in range(1, len(s) + 1):
    result.append(s[-i:])
print(" ".join(result))