total = 0
smallest = 2

for number in range(1, 51):
    if number % 2 == 0:
        total += number
        if number < smallest:
            smallest = number

print("Sum of even numbers 1-50:", total)
print("smallest even number:", smallest)