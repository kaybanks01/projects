total = 0
product = 1
smallest = None
largest = None

for count in range(4):
    number = int(input(f'Enter integer {count + 1}: '))

    total = total + number
   
    product = product * number

    if smallest is None or number < smallest:
        smallest = number
  
    if largest is None or number > largest:
        largest = number

average = total / 4

print(f'Sum:      {total}')
print(f'Average:  {average:.2f}')
print(f'Product:  {product}')
print(f'Smallest: {smallest}')
print(f'Largest:  {largest}')