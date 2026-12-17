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
'''

