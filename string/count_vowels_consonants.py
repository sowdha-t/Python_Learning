input_text = "Automation Testing"

vowels = set('aeiouAEIOU')
print(vowels)
vowel_count = 0
consonant_count = 0

for char in input_text:
    if not char.isalpha():
        continue
    elif char in vowels:
        vowel_count += 1
    else:
        consonant_count += 1

print(f"{vowel_count} vowels and {consonant_count} consonants")

numbers = [10, 20, 30, 40, 50]

for i in numbers:
    for j in numbers:
        print(i, j)