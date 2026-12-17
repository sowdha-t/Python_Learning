results = ["Pass", "Fail", "Pass", "Pass", "Fail", "Skip"]
'''
Write a Python program to:
1. Count the number of passed tests.
2. Count the number of failed tests.
3. Count the number of skipped tests.
4. Calculate the overall pass percentage.
'''

#this is my approach
result_dict = {
    "Pass": 0,
    "Fail": 0,
    "Skip": 0
}

for result in results:
    result_dict[result] += 1

print(result_dict)

print(f"Passed: {result_dict['Pass']}")
print(f"Failed: {result_dict['Fail']}")
print(f"Skipped: {result_dict['Skip']}")
result_count = len(results)
pass_percentage = (result_dict['Pass'] / result_count ) * 100

print(f"Pass percentage: {pass_percentage}")


#AI approach
pass_count = results.count("Pass")
print(f"Pass count: {pass_count}")
fail_count = results.count("Fail")
print(f"Fail count: {fail_count}")
skipped_count = results.count("Skip")
print(f"Skipped count: {skipped_count}")

'''
Write a Python program to identify duplicate elements in the list without using set() or count().
Additional requirements:
1. Print each duplicate only once.
2. Maintain the original order of appearance.

'''
numbers = [10, 20, 30, 10, 40, 20, 50, 30, 60]

num_dict = {}
duplicates = []
for number in numbers:
    if num_dict.get(number) is None:
        num_dict[number] = 1
    else:
        num_dict[number] += 1
        if num_dict[number] == 2:
            duplicates.append(number)

print(num_dict)
print(duplicates)

'''
Can you identify duplicate elements in a list
 using only one for loop and without maintaining a frequency dictionary?
 '''
numbers_list = [10, 20, 10, 30, 10, 20, 40]
unique_list = []
dupli = []
for number in numbers_list:
    if number not in unique_list:
        unique_list.append(number)
    elif number not in dupli: #for having unique duplicate list 
        dupli.append(number)

print(unique_list)
print(dupli)



