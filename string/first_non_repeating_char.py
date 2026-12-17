def first_non_repeating(input_text):
    result_dict = {}

    for char in input_text.lower():
        if char.isspace():
            continue
        result_dict[char] = result_dict.get(char, 0) + 1

    for char, count in result_dict.items():
        if count == 1:
            return char

    return None

print(first_non_repeating("Programming"))
print(first_non_repeating("aabbcc"))

