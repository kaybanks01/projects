print("sum of even numbers 1-50")

total = 0

for number in range(1, 51):
    if number % 2 == 0:
        total += number
       
print("Sum of even numbers 1-50:", total)
