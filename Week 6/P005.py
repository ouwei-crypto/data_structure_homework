# -*- coding: utf-8 -*-
import math
nums = list(map(int, input().split()))
result = nums[0]
for num in nums[1:]:
    result = math.gcd(result, num)
print(result)
print(*nums)