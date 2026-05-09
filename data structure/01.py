def check_brackets(s):

    stack = []


    mapping = {")": "(", "]": "[", "}": "{"}


    for char in s:

        if char in mapping.values():

            stack.append(char)


        elif char in mapping:

            if not stack:
                return "NO"


            top_element = stack.pop()
            if mapping[char] != top_element:
                return "NO"


    if not stack:
        return "YES"
    else:
        return "NO"



input_str = input()
print(check_brackets(input_str))