def find_largest(numbers):

    largest_number = numbers[0]
    for current_number in numbers:
        if current_number > largest_number:
            largest_number = current_number
    return largest_number

numbers = [101, 24, 27, 54, 98, 72, 32, 91, 48]
result = find_largest(numbers)

print("The largest number in the list is:", result)
