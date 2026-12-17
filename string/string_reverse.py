
#By using slicing approach
input_str = "automation"
print(input_str[::-1])

#By using concat approach
rev_str = ''
for char in input_str:
    rev_str = char + rev_str

print(rev_str)


#By using list approach
rev_list = []
for char in input_str:
    rev_list.insert(0,char)

rev_str = ''.join(rev_list)
print(rev_str)

#using two pointers

input = "automation"
char_list = list(input)
left_pointer = 0
right_pointer = len(input)-1

while left_pointer < right_pointer:
    char_list[left_pointer], char_list[right_pointer] = char_list[right_pointer], char_list[left_pointer]
    left_pointer += 1
    right_pointer -= 1

print("".join(char_list))
