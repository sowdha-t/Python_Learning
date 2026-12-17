input = "proGra mming"

result_dict = {}
dupli_list = []
'''
for char in input.lower():
    if char.isspace():
        continue
    if result_dict.get(char) is None:
        result_dict[char] = 1
    else:
        result_dict[char] += 1
        if result_dict[char] == 2:
            dupli_list.append(char)'''


for char in input.lower():
    if char.isspace():
        continue
    result_dict[char] = result_dict.get(char, 0) + 1
    if result_dict[char] == 2:
        dupli_list.append(char)

print(result_dict)
print(dupli_list)