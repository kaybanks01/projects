lenght = int(input("Enter lenght (1-10): "))

for row in range(1, lenght + 1):
    for col in range(row):
        print('*', end='')
    print()
