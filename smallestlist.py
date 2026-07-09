def find_smallest(numbers):

    smallest_number = numbers[0]
    for current_number in numbers:
        if current_number < smallest_number:
            smallest_number = current_number
    return smallest_number

numbers = [101, 24, 27, 54, 98, 72, 32, 91, 48]
result = find_smallest(numbers)

print("The smallest number in the list is:", result)








