largest  = None
second   = None

for count in range(1, 11):
    
    number = int(input(f'Enter number {count}: '))
    
    if largest is None or number > largest:
        second  = largest   
        largest = number   
    
    elif number > second or second is None:
        second = number

print(f'\nLargest number: {largest}')
print(f'Second largest number: {second}')