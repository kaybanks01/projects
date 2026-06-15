for row in range(1, 10):
    for col in range(row):
        print('*', end='')
    print()

print() 

for row in range(9, 0, -1):
    for col in range(row):
        print('*', end='')
    print()

print()  

for row in range(1, 10):
    for space in range(9 - row):
        print(' ', end='')
    for col in range(row):
        print('*', end='')
    print()

print() 

for row in range(9, 0, -1): 
    for space in range(9 - row):
        print(' ', end='') 
    for col in range(row):
        print('*', end='')
    print()