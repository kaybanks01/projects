numbers = [10, 10, 9, 9]

def second_largest(nums):
    unique_numbers = list(set(nums))
    if len(unique_numbers) < 2:
        return "No second largest value."
    unique_numbers.sort(reverse=True)
    return unique_numbers[1]

print(second_largest(numbers))