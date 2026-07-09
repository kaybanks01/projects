numbers = [10,24,27,54,98,7,32,9,1]

largest_number = numbers[0]

for current_number in numbers:
    if current_number > largest_number:
        largest_number = current_number

print("The largest number in the list is:", largest_number)
