total = 0
largest = 0

for number in range(1, 51):
    if number % 2 == 0:
        total += number
        if number >= largest:
            largest = number

print("Sum of even numbers 1-50:", total)

print("Largest even number:", largest)