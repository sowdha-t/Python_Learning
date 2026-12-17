str_list = ["madam","hello","level"]

def check_palindrome_using_slicing(input_str):
    return input_str == input_str[::-1]


def check_palindrome(input_str):
    left_pointer = 0
    right_pointer = len(input_str) - 1
    while left_pointer < right_pointer:
        if input_str[left_pointer] != input_str[right_pointer]:
            return False
        left_pointer += 1
        right_pointer -= 1
    return True

for str in str_list:
    if check_palindrome_using_slicing(str):
        print(f"Input:{str} Output:{True}")
    else:
        print(f"Input:{str} Output:{False}")

for str in str_list:
    if check_palindrome(str):
        print(f"Input:{str} Output:{True}")
    else:
        print(f"Input:{str} Output:{False}")