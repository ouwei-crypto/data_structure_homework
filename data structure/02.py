decimal_str, base_str = input().split()
decimal_num = int(decimal_str)
target_base = int(base_str)
if target_base == 2:
    result = bin(decimal_num)[2:]
elif target_base == 8:
    result = oct(decimal_num)[2:]
elif target_base == 16:
    result = hex(decimal_num)[2:].upper()
print(result)