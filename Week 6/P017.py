# -*- coding: utf-8 -*-
s = input()
result = ""
for char in s:
    if char not in result:
        result += char
print(result)