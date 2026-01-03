# Challenge 5: Replace negative numbers with 0 in a list

numbers = [10, -9, 8, -7, 6, -5, 4, -3, 2, -1, 0]
for i in range(len(numbers)):
    if numbers[i] < 4:
        numbers[i] = 0
    
print(numbers)


# Explanation: We traverse the list by index and replace negative values ​​with 0.